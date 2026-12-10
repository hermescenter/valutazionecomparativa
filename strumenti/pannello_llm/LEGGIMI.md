# Pannello LLM

Manda la stessa domanda a più chat web di modelli linguistici (ChatGPT, Gemini, Grok, Mistral, DeepSeek, Qwen, GLM) aperte nel Chrome condiviso del server, e salva le risposte in `revisioni/llm/<data>-<domanda>/`.

Lo usiamo per due cose:
- far **rivedere** requisiti e skill da modelli diversi da quello che li ha scritti;
- chiedere ai modelli di **cercare documenti** da aggiungere alla base dati.

```
python3 strumenti/pannello_llm/pannello.py ricerca-documenti            # tutti i servizi
python3 strumenti/pannello_llm/pannello.py revisione-skill-analisi chatgpt,qwen
```

Le domande stanno in `domande/<nome>.txt`. Le domande di revisione si costruiscono da `premessa.md` più il testo degli skill.

## Regole

- **Le risposte sono di livello D:** opinioni di modelli, non fonti. Il 10/12/2026, delle 13 piste di documenti proposte dai modelli, 7 erano vere e 5 non verificabili. Un modello aveva scritto «verificato: sì» per piste che non abbiamo trovato. Un link entra nella base dati solo dopo averlo aperto e controllato, e lo scarica il crawler, che rispetta `robots.txt`.
- Una proposta di modifica di requisiti o skill si accetta solo dopo il controllo sulle fonti primarie. Ogni sintesi dice cosa è stato accettato e perché (`revisioni/llm/*-sintesi-*.md`).
- Gira come `ubuntu`, perché il CDP del Chrome condiviso (127.0.0.1:9223) è aperto solo a ubuntu e browser. Usa lo stesso lucchetto del pannello di EU-China Commons, quindi non si accavalla.
- Massimo circa 14 scambi per servizio al giorno, contando tutti i progetti.
- Il testo grezzo della pagina contiene la cronologia delle chat dell'account: resta in `~/llm-panel-raw`, mai nel repository. Nel repository va solo la conversazione, ripulita da nomi di account e indirizzi email.
- Il driver `cdp_chat.js` viene dal progetto EU-China Commons. Qui salva anche i link della pagina, perché il solo testo perde gli indirizzi.
- Installazione: `cd strumenti/pannello_llm && npm install` (serve `ws`).

## Stato dei servizi (10/12/2026)

- **Hanno risposto:** ChatGPT (chat temporanea), Grok, DeepSeek (con ricerca), Qwen.
- **Non raggiungibili:**
  - Gemini: errore del proxy (passa dal tunnel di casa);
  - Mistral: errore di caricamento;
  - GLM (Z.ai): pagina vuota.
