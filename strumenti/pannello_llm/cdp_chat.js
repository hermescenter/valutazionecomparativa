// usage: node cdp_chat.js <url> <promptfile> <outfile> [maxSec]
// Ripreso dal progetto EU-China Commons (tools/llm_panel/cdp_chat.js) di Hermes Center.
// Opens a new tab, types the prompt into the chat box, sends, waits until the page text is stable, saves innerText. Keeps the tab open.
const WebSocket = require('ws'); const fs = require('fs');
const [url, pf, out, maxS='300'] = process.argv.slice(2);
const prompt = fs.readFileSync(pf, 'utf8').trim();
const sleep = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  const t = await (await fetch('http://127.0.0.1:9223/json/new?' + encodeURI(url), {method: 'PUT'})).json();
  const ws = new WebSocket(t.webSocketDebuggerUrl); await new Promise(r => ws.on('open', r));
  let n = 0; const pend = {};
  ws.on('message', m => { const r = JSON.parse(m); if (pend[r.id]) { pend[r.id](r); delete pend[r.id]; } });
  const send = (method, params = {}) => new Promise(r => { const id = ++n; pend[id] = r; ws.send(JSON.stringify({id, method, params})); });
  const ev = async e => (await send('Runtime.evaluate', {expression: e, returnByValue: true, awaitPromise: true})).result?.result?.value;
  await sleep(8000);
  for (const lab of (process.env.ENSURE_ON || '').split(',').filter(Boolean)) {
    const r = await ev(`(()=>{const sp=[...document.querySelectorAll('span,div,button')].find(x=>x.innerText&&x.innerText.trim()===${JSON.stringify(lab)}&&x.children.length<=2);if(!sp)return 'nolabel';let p=sp;for(let i=0;i<3&&p;i++){if(/toggle|switch|chip|btn|button/i.test(p.className+' '+p.tagName)){break}p=p.parentElement}p=p||sp;if(/selected|active|checked/i.test(p.className)||p.getAttribute('aria-pressed')==='true')return 'already-on';p.click();return 'clicked'})()`);
    console.log('toggle', lab, r); await sleep(800);
  }
  const ok = await ev(`(()=>{const c=[...document.querySelectorAll('textarea,[contenteditable=true],[contenteditable=plaintext-only]')].filter(e=>e.offsetParent&&e.offsetWidth*e.offsetHeight>0).sort((a,b)=>b.offsetWidth*b.offsetHeight-a.offsetWidth*a.offsetHeight);const e=c[0];if(!e)return 'nobox';e.focus();return e.tagName})()`);
  console.log('box', ok); if (ok === 'nobox') { process.exit(2); }
  await send('Input.insertText', {text: prompt}); await sleep(2500);
  const clicked = await ev(`(()=>{const b=[...document.querySelectorAll('button,[role=button]')].filter(x=>!x.disabled&&x.getAttribute('aria-disabled')!=='true'&&x.offsetParent&&/^(send|submit|invia|send message|invia messaggio|发送|发送消息)/i.test((x.getAttribute('aria-label')||x.getAttribute('title')||'').trim()));if(b.length){b[b.length-1].click();return 'click'}return 'none'})()`);
  console.log('send', clicked);
  if (clicked !== 'click') {
    await send('Input.dispatchKeyEvent', {type: 'keyDown', key: 'Enter', code: 'Enter', windowsVirtualKeyCode: 13, text: '\r'});
    await send('Input.dispatchKeyEvent', {type: 'keyUp', key: 'Enter', code: 'Enter', windowsVirtualKeyCode: 13});
  }
  let last = '', same = 0; const t0 = Date.now();
  while (Date.now() - t0 < maxS * 1000) {
    await sleep(10000); const txt = await ev('document.body.innerText') || '';
    if (txt === last && txt.length > prompt.length) { if (++same >= 5 && !/Searching the web|Ricerca nel web in corso|in corso…|搜索中|正在搜索|正在思考|Thinking\.\.\.|Generating/i.test(last.slice(-300))) break; } else same = 0; last = txt;
  }
  const links = await ev(`[...new Set([...document.querySelectorAll('main a[href], [role=main] a[href], article a[href], a[href]')].map(a=>a.href).filter(h=>/^https?:/.test(h)&&!h.includes(location.hostname)))].join('\\n')`) || '';
  fs.writeFileSync(out, (await ev('location.href')) + '\n' + last + '\n\n=== LINK NELLA PAGINA ===\n' + links); console.log('saved', out, last.length); ws.close(); if (!process.env.KEEP) await fetch('http://127.0.0.1:9223/json/close/' + t.id);
})();
