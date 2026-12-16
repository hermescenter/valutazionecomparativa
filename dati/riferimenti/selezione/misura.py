#!/usr/bin/env python3
"""Misura riproducibile dei repository dei candidati (selezione delle alternative a M365, #77).

Uso:
    python3 dati/riferimenti/selezione/misura.py            # misura tutto (usa la cache del giorno)
    python3 dati/riferimenti/selezione/misura.py --solo nextcloud,opendesk
    python3 dati/riferimenti/selezione/misura.py --rifai      # ignora la cache

Legge `candidati.yaml` e scrive:
    misure/<host>__<percorso>.json   una misura per repository (cache)
    misure.json                      tutte le misure, con data e fonte di ogni dato

Fonti e API (tutte pubbliche, sola lettura):
- GitHub GraphQL e REST (con il token di `gh auth token`): commit, autori, rilasci, tag,
  politica di sicurezza, avvisi di sicurezza pubblicati, ricerca delle issue.
- GitLab REST v4 (gitlab.com, gitlab.opencode.de): commit, rilasci, tag.
- git (solo lettura, clone «bare» senza blob in misure/git/) per i repository senza API (Kolab/Phabricator).
- OpenSSF Scorecard: https://api.scorecard.dev/projects/github.com/<owner>/<repo>
- OpenSSF Best Practices: https://www.bestpractices.dev/projects.json?url=<repo>

Etichetta: user agent dichiarato `valutazionecomparativa-research/1.0`; pause tra le richieste
(GitHub: limiti dichiarati nelle intestazioni; ricerca: 1 richiesta ogni 2,5 s; altri siti: >= 3-5 s).
"""
import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
import time
import urllib.parse
from collections import Counter, defaultdict

import requests
import yaml

QUI = os.path.dirname(os.path.abspath(__file__))
UA = "valutazionecomparativa-research/1.0"
OGGI = dt.date.fromisoformat(os.environ["DATA_MISURA"]) if os.environ.get("DATA_MISURA") else dt.date.today()
SINCE = (OGGI - dt.timedelta(days=365)).isoformat() + "T00:00:00Z"
SINCE_24 = (OGGI - dt.timedelta(days=730)).isoformat()

S = requests.Session()
S.headers["User-Agent"] = UA
_TOKEN = None


def token():
    global _TOKEN
    if _TOKEN is None:
        _TOKEN = subprocess.run(["gh", "auth", "token"], capture_output=True, text=True).stdout.strip()
    return _TOKEN


def get(url, headers=None, params=None, pausa=0.0, tentativi=4):
    for i in range(tentativi):
        try:
            r = S.get(url, headers=headers or {}, params=params, timeout=60)
        except requests.RequestException as e:
            if i == tentativi - 1:
                raise
            time.sleep(10 * (i + 1))
            continue
        if r.status_code in (429, 502, 503, 504) or (r.status_code == 403 and "rate limit" in r.text.lower()):
            attesa = int(r.headers.get("Retry-After", "0") or 0) or 30 * (i + 1)
            reset = r.headers.get("X-RateLimit-Reset")
            if r.headers.get("X-RateLimit-Remaining") == "0" and reset:
                attesa = max(attesa, int(reset) - int(time.time()) + 5)
            print(f"  attendo {attesa}s ({r.status_code}) {url}", file=sys.stderr)
            time.sleep(min(attesa, 900))
            continue
        time.sleep(pausa)
        return r
    return r


def gh_headers():
    return {"Authorization": f"bearer {token()}", "Accept": "application/vnd.github+json"}


def graphql(query, variables):
    for i in range(5):
        r = S.post("https://api.github.com/graphql", json={"query": query, "variables": variables},
                   headers=gh_headers(), timeout=120)
        if r.status_code == 200:
            d = r.json()
            if "errors" in d and not d.get("data"):
                msg = json.dumps(d["errors"])[:300]
                if "timeout" in msg.lower() or "something went wrong" in msg.lower():
                    time.sleep(10 * (i + 1))
                    continue
                raise RuntimeError(msg)
            rem = r.headers.get("X-RateLimit-Remaining")
            if rem and int(rem) < 50:
                time.sleep(max(0, int(r.headers.get("X-RateLimit-Reset", "0")) - int(time.time())) + 5)
            return d["data"]
        time.sleep(15 * (i + 1))
    raise RuntimeError(f"GraphQL {r.status_code}: {r.text[:300]}")


# ---------- attribuzione delle organizzazioni (CHAOSS «Organizational Diversity», «Elephant Factor») ----------
GENERICI = re.compile(
    r"(^|\.)(gmail|googlemail|outlook|hotmail|live|msn|yahoo|ymail|gmx|web|posteo|protonmail|proton|pm|icloud|me|mac|"
    r"mailbox|fastmail|tutanota|tuta|aol|qq|163|126|yeah|sina|foxmail|yandex|mail|free|orange|laposte|libero|tiscali|"
    r"virgilio|alice|riseup|disroot|hey|zoho|seznam|wp|o2|t-online|arcor|freenet|bluewin|hispeed|telenet|skynet|"
    r"btinternet|sky|comcast|verizon|att|rocketmail|inbox|ukr|bk|list|rambler|naver|hanmail|daum|rediffmail|"
    r"example|localhost|localdomain|users|noreply|none|invalid|local|lan|home|github|gitlab|codeberg|duck|"
    r"anonaddy|simplelogin|kolabnow|disroot|systemli|tutamail|onet|interia|abv|mailfence|hushmail|zohomail|"
    r"fsfe|debian|ubuntu|fedoraproject|kde|gnome|apache|users\.sourceforge|sourceforge|openmailbox|vivaldi|"
    r"ik|startmail|ctemplar|cock|airmail|e\.email|murena|net-c|aleeas|passmail|163mail)\.[a-z.]+$"
)
SLD = {"co.uk", "org.uk", "ac.uk", "com.au", "com.br", "co.jp", "gv.at", "co.at", "or.at", "ac.at", "com.cn", "co.in",
       "gouv.fr", "com.tr", "co.za", "com.ar", "com.mx", "co.nz", "ac.jp", "edu.au", "com.sg", "com.tw", "co.kr",
       "gov.uk", "gov.it", "edu.cn", "net.au", "org.br", "co.il", "com.pl", "com.ua", "co.id"}
ALIAS = {
    "documentfoundation": "tdf", "libreoffice": "tdf", "collaboraoffice": "collabora", "collabora": "collabora",
    "jitsi": "8x8", "8x8": "8x8", "open-xchange": "open-xchange", "openxchange": "open-xchange", "ox": "open-xchange",
    "dovecot": "open-xchange", "matrix": "matrix.org", "vector": "element", "element": "element", "new-vector": "element",
    "rocket": "rocket.chat", "rocketchat": "rocket.chat", "nextcloud": "nextcloud", "owncloud": "owncloud",
    "kiteworks": "owncloud", "redhat": "red hat/ibm", "ibm": "red hat/ibm", "zextras": "zextras",
    "synacor": "synacor/zimbra", "zimbra": "synacor/zimbra", "linagora": "linagora", "xwiki": "xwiki",
    "cryptpad": "xwiki", "univention": "univention", "openproject": "openproject", "finn": "openproject",
    "mattermost": "mattermost", "wire": "wire", "zulip": "kandra/zulip", "zulipchat": "kandra/zulip",
    "kandralabs": "kandra/zulip", "gristlabs": "grist labs", "getgrist": "grist labs", "grist": "grist labs",
    "beta": "dinum", "numerique": "dinum", "modernisation": "dinum", "anct": "anct", "zendis": "zendis",
    "egroupware": "egroupware", "stylite": "egroupware", "metaways": "metaways", "tine-groupware": "metaways",
    "grommunio": "grommunio", "alinto": "alinto", "inverse": "alinto", "kolabsystems": "apheleia/kolab",
    "apheleia-it": "apheleia/kolab", "kolab": "apheleia/kolab", "seafile": "seafile", "seafile-ltd": "seafile",
    "onlyoffice": "ascensio/onlyoffice", "ascensio": "ascensio/onlyoffice", "bigbluebutton": "bigbluebutton",
    "blindsidenetworks": "blindside", "mconf": "mconf", "stalw": "stalwart", "stalwartlabs": "stalwart",
    "mozilla": "mozilla", "thunderbird": "mozilla", "mzla": "mozilla", "fastmailteam": "fastmail",
    "messagingengine": "fastmail", "intermesh": "intermesh", "group-office": "intermesh", "tinc": "tinc/mailcow",
    "servercow": "tinc/mailcow", "euro-office": "euro-office", "ionos": "ionos", "allotropia": "allotropia",
    "cib": "cib", "suse": "suse", "canonical": "canonical", "google": "google", "microsoft": "microsoft",
    "etherpad": "etherpad", "mailcow": "tinc/mailcow", "dataport": "dataport", "opencode": "zendis",
}


def dominio_registrabile(email):
    email = (email or "").strip().lower()
    if "@" not in email:
        return None
    dom = email.rsplit("@", 1)[1].strip(">").strip()
    if not dom or "." not in dom or dom.endswith("noreply.github.com") or dom.endswith(".local"):
        return None
    parti = dom.split(".")
    if len(parti) >= 3 and ".".join(parti[-2:]) in SLD:
        reg = ".".join(parti[-3:])
    else:
        reg = ".".join(parti[-2:])
    if GENERICI.search(reg):
        return None
    return reg


def norm_org(chiave):
    if not chiave:
        return None
    k = chiave.lower().strip().lstrip("@").strip()
    k = re.sub(r"https?://", "", k)
    k = re.sub(r"[,.()]+", " ", k)
    k = re.sub(r"\b(gmbh|inc|ltd|limited|sas|sa|srl|s r l|ag|llc|corp|corporation|co|bv|oy|ab|as|se|kg|plc|spa|s p a|"
               r"the|company|technologies|technology|group|software|labs?)\b", " ", k)
    k = re.sub(r"\s+", " ", k).strip()
    if not k or k in {"none", "n/a", "na", "-", "freelance", "freelancer", "self", "self-employed", "independent",
                      "student", "home", "personal", "private", "individual", "me", "myself", "nope", "retired"}:
        return None
    primo = k.split(" ")[0].split(".")[0]
    for a, v in ALIAS.items():
        if primo == a or k == a:
            return v
    return primo


def personale(org, nome, login):
    """Vero se la «organizzazione» è in realtà il dominio o il nome personale del contributore."""
    if not org:
        return False
    o = re.sub(r"[^a-z0-9]", "", org.lower())
    if login and o == re.sub(r"[^a-z0-9]", "", login.lower()):
        return True
    parti = [re.sub(r"[^a-z0-9]", "", t) for t in re.split(r"[\s.\-_]+", (nome or "").lower())]
    parti = [t for t in parti if len(t) >= 4]
    if any(t in o for t in parti):
        return True
    if parti and o == "".join(parti):
        return True
    return False


def org_di(email, company, nome=None, login=None):
    reg = dominio_registrabile(email)
    if reg:
        o = norm_org(reg.split(".")[0])
        if o and not personale(o, nome, login):
            return o, "dominio email"
    o = norm_org(company)
    if o and not personale(o, nome, login):
        return o, "campo company del profilo GitHub"
    return None, None


BOT = re.compile(r"(\[bot\]|\bbot\b|-bot\b|bot@|dependabot|renovate|github-actions|weblate|transifex|pootle|"
                 r"jenkins|translat|i18n|crowdin|semantic-release|greenkeeper|snyk|mergify|pre-commit|"
                 r"actions-user|nextcloud-command|gitlab-ci|ci@|buildbot|release-?bot|localization|automation)", re.I)


def e_bot(nome, email, login):
    s = " ".join(x for x in (nome, email, login) if x)
    return bool(BOT.search(s))


def fattore_50(conteggi):
    """Numero minimo di chiavi che coprono almeno il 50% del totale (CHAOSS Bus/Elephant factor)."""
    tot = sum(conteggi.values())
    if tot == 0:
        return 0
    s = 0
    for i, (_, n) in enumerate(sorted(conteggi.items(), key=lambda x: -x[1]), 1):
        s += n
        if s * 2 >= tot:
            return i
    return len(conteggi)


PRERELEASE = re.compile(r"(rc|beta|alpha|nightly|dev|pre|snapshot|test|preview|canary)", re.I)


# ---------- GitHub ----------
Q_REPO = """
query($o:String!,$n:String!){ repository(owner:$o,name:$n){
  nameWithOwner isArchived isFork isMirror createdAt pushedAt stargazerCount forkCount
  licenseInfo{spdxId name} hasIssuesEnabled isSecurityPolicyEnabled securityPolicyUrl
  defaultBranchRef{name}
  releases(first:60, orderBy:{field:CREATED_AT,direction:DESC}){ totalCount nodes{tagName name publishedAt createdAt isPrerelease isDraft} }
  refs(refPrefix:"refs/tags/", first:100, orderBy:{field:TAG_COMMIT_DATE,direction:DESC}){ totalCount
    nodes{ name target{ __typename ... on Commit{committedDate} ... on Tag{tagger{date} target{... on Commit{committedDate}}} } } }
}}"""
Q_HIST = """
query($o:String!,$n:String!,$since:GitTimestamp!,$c:String){ repository(owner:$o,name:$n){ defaultBranchRef{ target{ ... on Commit{
  history(since:$since, first:100, after:$c){ totalCount pageInfo{hasNextPage endCursor}
    nodes{ oid committedDate author{ email name user{ login company } } } } } } } } }"""


def misura_github(path):
    o, n = path.split("/", 1)
    d = graphql(Q_REPO, {"o": o, "n": n})["repository"]
    out = {"host": "github", "repo": path, "url": f"https://github.com/{path}",
           "api": ["https://api.github.com/graphql (repository, releases, refs, history)"]}
    out.update({
        "archiviato": d["isArchived"], "fork": d["isFork"], "mirror": d["isMirror"], "creato": d["createdAt"],
        "ultimo_push": d["pushedAt"], "stelle": d["stargazerCount"], "fork_n": d["forkCount"],
        "licenza_spdx": (d["licenseInfo"] or {}).get("spdxId"), "issues_abilitate": d["hasIssuesEnabled"],
        "politica_sicurezza": d["isSecurityPolicyEnabled"], "politica_sicurezza_url": d["securityPolicyUrl"],
        "ramo": (d["defaultBranchRef"] or {}).get("name"),
    })
    rel = []
    for r in d["releases"]["nodes"]:
        if r["isDraft"]:
            continue
        rel.append({"tag": r["tagName"], "data": (r["publishedAt"] or r["createdAt"])[:10],
                    "pre": bool(r["isPrerelease"] or PRERELEASE.search(r["tagName"] or ""))})
    tags = []
    for t in d["refs"]["nodes"]:
        tg = t["target"] or {}
        data = tg.get("committedDate") or ((tg.get("tagger") or {}).get("date")) or \
            ((tg.get("target") or {}).get("committedDate"))
        if data:
            tags.append({"tag": t["name"], "data": data[:10], "pre": bool(PRERELEASE.search(t["name"]))})
    out["rilasci_github_totale"] = d["releases"]["totalCount"]
    out["rilasci"] = rel
    out["tag"] = tags
    # storia dei commit degli ultimi 12 mesi
    autori = []
    c = None
    totale = None
    while True:
        h = graphql(Q_HIST, {"o": o, "n": n, "since": SINCE, "c": c})["repository"]["defaultBranchRef"]["target"]["history"]
        totale = h["totalCount"]
        for x in h["nodes"]:
            a = x["author"] or {}
            u = a.get("user") or {}
            autori.append({"email": a.get("email"), "nome": a.get("name"), "login": u.get("login"),
                           "company": u.get("company"), "data": x["committedDate"][:10]})
        if not h["pageInfo"]["hasNextPage"]:
            break
        c = h["pageInfo"]["endCursor"]
        time.sleep(0.3)
    out["commit_12m_totale"] = totale
    out["_autori"] = autori
    # avvisi di sicurezza pubblicati (GHSA) del repository
    r = get(f"https://api.github.com/repos/{path}/security-advisories", headers=gh_headers(),
            params={"state": "published", "per_page": 100}, pausa=0.5)
    if r.status_code == 200:
        adv = r.json()
        out["avvisi_sicurezza_pubblicati"] = len(adv)
        out["avvisi_sicurezza_24m"] = sum(1 for a in adv if (a.get("published_at") or "")[:10] >= SINCE_24)
        out["avvisi_con_cve"] = sum(1 for a in adv if a.get("cve_id"))
    else:
        out["avvisi_sicurezza_pubblicati"] = None
    out["api"].append(f"https://api.github.com/repos/{path}/security-advisories?state=published")
    # issue aperte e chiuse negli ultimi 12 mesi (API di ricerca; CHAOSS «Issues New / Issues Closed»)
    if d["hasIssuesEnabled"]:
        q0 = f"repo:{path} is:issue created:>={SINCE[:10]}"
        r1 = get("https://api.github.com/search/issues", headers=gh_headers(), params={"q": q0, "per_page": 1}, pausa=2.5)
        r2 = get("https://api.github.com/search/issues", headers=gh_headers(),
                 params={"q": q0 + " is:closed", "per_page": 1}, pausa=2.5)
        if r1.status_code == 200 and r2.status_code == 200:
            out["issue_aperte_12m"] = r1.json()["total_count"]
            out["issue_aperte_12m_poi_chiuse"] = r2.json()["total_count"]
        out["api"].append(f"https://api.github.com/search/issues?q={urllib.parse.quote(q0)}")
    # OpenSSF Scorecard
    r = get(f"https://api.scorecard.dev/projects/github.com/{path}", pausa=1.0)
    if r.status_code == 200:
        sc = r.json()
        out["scorecard"] = {"punteggio": sc.get("score"), "data": (sc.get("date") or "")[:10],
                            "versione": (sc.get("scorecard") or {}).get("version"),
                            "controlli": {c["name"]: c.get("score") for c in sc.get("checks", [])}}
    else:
        out["scorecard"] = None
    out["api"].append(f"https://api.scorecard.dev/projects/github.com/{path}")
    return out


# ---------- GitLab ----------
def misura_gitlab(base, path, pausa):
    enc = urllib.parse.quote(path, safe="")
    api = f"{base}/api/v4/projects/{enc}"
    out = {"host": "gitlab", "repo": path, "url": f"{base}/{path}", "api": [api]}
    r = get(api, params={"license": "true"}, pausa=pausa)
    if r.status_code != 200:
        out["errore"] = f"{r.status_code} {r.text[:200]}"
        return out
    p = r.json()
    out.update({"archiviato": p.get("archived"), "creato": p.get("created_at"),
                "ultimo_push": p.get("last_activity_at"), "stelle": p.get("star_count"), "fork_n": p.get("forks_count"),
                "licenza_spdx": ((p.get("license") or {}).get("key") or "").upper() or None,
                "ramo": p.get("default_branch"), "mirror": bool(p.get("mirror")),
                "issues_abilitate": p.get("issues_enabled")})
    autori = []
    pagina = 1
    while True:
        r = get(f"{api}/repository/commits", params={"since": SINCE, "per_page": 100, "page": pagina}, pausa=pausa)
        if r.status_code != 200:
            out["errore_commit"] = f"{r.status_code}"
            break
        lst = r.json()
        for x in lst:
            autori.append({"email": x.get("author_email"), "nome": x.get("author_name"), "login": None,
                           "company": None, "data": (x.get("committed_date") or "")[:10]})
        if len(lst) < 100:
            break
        pagina += 1
    out["commit_12m_totale"] = len(autori)
    out["_autori"] = autori
    out["api"].append(f"{api}/repository/commits?since={SINCE}")
    r = get(f"{api}/releases", params={"per_page": 100}, pausa=pausa)
    out["rilasci"] = [{"tag": x["tag_name"], "data": (x.get("released_at") or x.get("created_at"))[:10],
                       "pre": bool(PRERELEASE.search(x["tag_name"]))} for x in (r.json() if r.status_code == 200 else [])]
    r = get(f"{api}/repository/tags", params={"per_page": 100, "order_by": "updated"}, pausa=pausa)
    out["tag"] = [{"tag": x["name"], "data": ((x.get("commit") or {}).get("committed_date") or "")[:10],
                   "pre": bool(PRERELEASE.search(x["name"]))} for x in (r.json() if r.status_code == 200 else [])]
    out["api"] += [f"{api}/releases", f"{api}/repository/tags"]
    out["politica_sicurezza"] = None
    out["scorecard"] = None
    return out


# ---------- git (senza API) ----------
def misura_git(url):
    nome = re.sub(r"[^A-Za-z0-9]+", "_", url)
    cart = os.path.join(QUI, "misure", "git", nome)
    if not os.path.isdir(cart):
        subprocess.run(["git", "clone", "--bare", "--filter=blob:none", "--quiet", url, cart], check=True,
                       env={**os.environ, "GIT_TERMINAL_PROMPT": "0"}, timeout=1800)
    else:
        subprocess.run(["git", "--git-dir", cart, "fetch", "--quiet", "--tags", "origin", "+refs/heads/*:refs/heads/*"],
                       check=False)
    log = subprocess.run(["git", "--git-dir", cart, "log", "HEAD", f"--since={SINCE}", "--format=%ae%x09%an%x09%cs"],
                         capture_output=True, text=True).stdout.splitlines()
    autori = [{"email": l.split("\t")[0], "nome": l.split("\t")[1], "login": None, "company": None,
               "data": l.split("\t")[2]} for l in log if l]
    tags = subprocess.run(["git", "--git-dir", cart, "for-each-ref", "refs/tags", "--sort=-creatordate",
                           "--format=%(refname:short)%09%(creatordate:short)"], capture_output=True, text=True).stdout
    tags = [{"tag": t.split("\t")[0], "data": t.split("\t")[1], "pre": bool(PRERELEASE.search(t.split("\t")[0]))}
            for t in tags.splitlines()[:200] if "\t" in t]
    primo = subprocess.run(["git", "--git-dir", cart, "log", "HEAD", "--reverse", "--format=%cs", "--max-parents=0"],
                           capture_output=True, text=True).stdout.split("\n")[0]
    ultimo = subprocess.run(["git", "--git-dir", cart, "log", "HEAD", "-1", "--format=%cs"],
                            capture_output=True, text=True).stdout.strip()
    return {"host": "git", "repo": url, "url": url, "api": [f"git clone --bare --filter=blob:none {url}; git log --since={SINCE}"],
            "creato": primo, "ultimo_push": ultimo, "commit_12m_totale": len(autori), "_autori": autori,
            "rilasci": [], "tag": tags, "politica_sicurezza": None, "scorecard": None}


def best_practices(url_repo):
    r = get("https://www.bestpractices.dev/en/projects.json", params={"url": url_repo}, pausa=5.0)
    if r.status_code != 200:
        return None
    try:
        lst = r.json()
    except ValueError:
        return None
    if not lst:
        return {"trovato": False}
    pari = [x for x in lst if (x.get("repo_url") or "").rstrip("/").lower() == url_repo.rstrip("/").lower()]
    if not pari:
        return {"trovato": False, "risultati_simili": [x.get("name") for x in lst[:5]]}
    p = pari[0]
    return {"trovato": True, "id": p.get("id"), "livello": p.get("badge_level"),
            "percentuale": p.get("tiered_percentage"), "url": f"https://www.bestpractices.dev/projects/{p.get('id')}"}


def sintesi_autori(autori):
    umani = [a for a in autori if not e_bot(a["nome"], a["email"], a["login"])]
    per_persona = Counter()
    org_persona = {}
    fonte_org = Counter()
    for a in umani:
        chiave = (a["login"] or (a["email"] or "").lower() or a["nome"] or "?").lower()
        per_persona[chiave] += 1
        o, f = org_di(a["email"], a["company"], a["nome"], a["login"])
        if o and chiave not in org_persona:
            org_persona[chiave] = o
            fonte_org[f] += 1
    per_org = Counter()
    sconosciuti = 0
    for p, n in per_persona.items():
        if p in org_persona:
            per_org[org_persona[p]] += n
        else:
            sconosciuti += n
    tot = sum(per_persona.values())
    top_org, top_n = (per_org.most_common(1)[0] if per_org else (None, 0))
    return {
        "commit_umani_12m": tot,
        "commit_bot_12m": len(autori) - len(umani),
        "contributori_attivi_12m": len(per_persona),
        "contributori_con_almeno_5_commit": sum(1 for n in per_persona.values() if n >= 5),
        "bus_factor": fattore_50(per_persona),
        "organizzazioni_note": len(per_org),
        "organizzazioni_con_almeno_5pc": sum(1 for n in per_org.values() if tot and n / tot >= 0.05),
        "elephant_factor": fattore_50(per_org),
        "quota_commit_org_ignota": round(sconosciuti / tot, 3) if tot else None,
        "prima_org": top_org, "quota_prima_org": round(top_n / tot, 3) if tot else None,
        "prime_org": per_org.most_common(8),
        "fonte_attribuzione": dict(fonte_org),
    }


def sintesi_rilasci(m):
    rel = [r for r in m.get("rilasci", []) if not r["pre"] and r["data"]]
    fonte = "rilasci"
    if not rel:
        rel = [t for t in m.get("tag", []) if not t["pre"] and t["data"]]
        fonte = "tag"
    rel.sort(key=lambda r: r["data"], reverse=True)
    n12 = sum(1 for r in rel if r["data"] >= SINCE[:10])
    return {"fonte_rilasci": fonte, "rilasci_12m": n12, "ultimo_rilascio": rel[0]["data"] if rel else None,
            "ultimo_rilascio_tag": rel[0]["tag"] if rel else None,
            "primo_rilascio_visto": rel[-1]["data"] if rel else None}


def chiave_repo(rp):
    if rp["host"] == "github":
        return f"github__{rp['path']}"
    if rp["host"] == "gitlab":
        return f"gitlab__{urllib.parse.urlparse(rp['base']).netloc}__{rp['path']}"
    return f"git__{rp['url']}"


def misura_repo(rp, rifai=False):
    k = re.sub(r"[^A-Za-z0-9_.-]+", "_", chiave_repo(rp))
    f = os.path.join(QUI, "misure", k + ".json")
    if os.path.exists(f) and not rifai:
        with open(f) as fh:
            m = json.load(fh)
        if m.get("data_misura") == OGGI.isoformat():
            return m
    print(f"misuro {k}", file=sys.stderr)
    if rp["host"] == "github":
        m = misura_github(rp["path"])
    elif rp["host"] == "gitlab":
        m = misura_gitlab(rp["base"], rp["path"], rp.get("pausa", 1.0))
    else:
        m = misura_git(rp["url"])
    m["data_misura"] = OGGI.isoformat()
    m["finestra"] = f"{SINCE[:10]} - {OGGI.isoformat()}"
    m["sintesi_autori"] = sintesi_autori(m.get("_autori", []))
    m.update(sintesi_rilasci(m))
    bp_url = rp.get("bestpractices_url") or m["url"]
    m["best_practices"] = best_practices(bp_url)
    m["api"].append(f"https://www.bestpractices.dev/en/projects.json?url={bp_url}")
    with open(f, "w") as fh:
        json.dump(m, fh, ensure_ascii=False, indent=1)
    return m


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--solo", default="")
    ap.add_argument("--rifai", action="store_true")
    ap.add_argument("--ricalcola", action="store_true",
                    help="ricalcola le sintesi dalle misure in cache, senza rete")
    a = ap.parse_args()
    global misura_repo
    if a.ricalcola:
        _orig = misura_repo

        def misura_repo(rp, rifai=False):  # noqa: F811
            k = re.sub(r"[^A-Za-z0-9_.-]+", "_", chiave_repo(rp))
            f = os.path.join(QUI, "misure", k + ".json")
            with open(f) as fh:
                m = json.load(fh)
            m["sintesi_autori"] = sintesi_autori(m.get("_autori", []))
            m.update(sintesi_rilasci(m))
            with open(f, "w") as fh:
                json.dump(m, fh, ensure_ascii=False, indent=1)
            return m
    with open(os.path.join(QUI, "candidati.yaml")) as fh:
        cand = yaml.safe_load(fh)["candidati"]
    solo = set(x for x in a.solo.split(",") if x)
    risultati = {}
    percorso = os.path.join(QUI, "misure.json")
    if os.path.exists(percorso):
        with open(percorso) as fh:
            risultati = json.load(fh)
    for c in cand:
        if solo and c["id"] not in solo:
            continue
        ms = []
        for rp in c.get("repos", []):
            try:
                m = misura_repo(rp, a.rifai)
            except Exception as e:  # registra l'errore e prosegue
                print(f"  ERRORE {c['id']} {rp}: {e}", file=sys.stderr)
                m = {"repo": rp.get("path") or rp.get("url"), "errore": str(e)[:300]}
            m = {k: v for k, v in m.items() if k not in ("_autori",)}
            ms.append(m)
        # aggregato dei repository del candidato (unione degli autori)
        autori = []
        for rp in c.get("repos", []):
            k = re.sub(r"[^A-Za-z0-9_.-]+", "_", chiave_repo(rp))
            f = os.path.join(QUI, "misure", k + ".json")
            if os.path.exists(f):
                with open(f) as fh:
                    autori += json.load(fh).get("_autori", [])
        risultati[c["id"]] = {"data_misura": OGGI.isoformat(), "repos": ms,
                              "aggregato": sintesi_autori(autori) if autori else None}
        with open(percorso, "w") as fh:
            json.dump(risultati, fh, ensure_ascii=False, indent=1)
    print(f"scritto {percorso}", file=sys.stderr)


if __name__ == "__main__":
    main()
