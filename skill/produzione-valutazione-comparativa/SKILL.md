---
name: produzione-valutazione-comparativa
description: Aiuta un ufficio di una pubblica amministrazione italiana a scrivere il documento di valutazione comparativa delle soluzioni software (art. 68 CAD, Linee guida AgID) prima di un acquisto, rispettando i requisiti stringenti del progetto Valutazione Comparativa su riuso, software libero, cataloghi italiano ed europeo, TCO e motivazione, con sezione facoltativa sulla sovranità digitale. Usalo quando chiedono di preparare, completare o rivedere una valutazione comparativa o la relativa parte di una determina.
---

# Produzione di una valutazione comparativa (art. 68 CAD)

Versione 0.1 (10/12/2026) · progetto Valutazione Comparativa · https://valutazionecomparativa.it · requisiti: `requisiti.md` (in questa cartella)

## Principi

1. **Il documento deve soddisfare tutti i requisiti OBBLIGO e STRINGENTE** di `requisiti.md`, e in particolare quelli bloccanti (⛔). Prima di consegnarlo, verifica ogni requisito come farebbe lo skill `analisi-valutazione-comparativa`.
2. **Ordine obbligato:** esigenze → riuso → open source → (solo se serve) accertamento dell'impossibilità → proprietario e sviluppo ex novo → TCO → decisione.
3. **Non inventare fatti.** Prezzi, risultati di ricerca, requisiti e decisioni vengono dall'ufficio o da ricerche reali. Dove manca un dato, lascia un segnaposto evidente `[DA COMPLETARE: …]` e dillo.
4. **Neutralità tecnologica:** scrivi i requisiti come funzioni e risultati, mai come prodotti o marchi. Se l'utente li formula con un marchio, riformulali e segnalaglielo.
5. **Ricerche documentate.** Per Developers Italia e per il catalogo europeo registra data, parole chiave, filtri e risultati con link. Se hai strumenti di rete puoi interrogare:
   - Developers Italia: `https://api.developers.italia.it/v1/software` (pubblica, senza ricerca testuale: scarica e filtra per categoria, descrizione e `publiccodeYml`);
   - catalogo europeo: https://interoperable-europe.ec.europa.eu/eu-oss-catalogue (ricerca dal sito).
   Altrimenti fornisci all'utente le istruzioni di ricerca e una tabella da compilare.
6. **Linguaggio semplice**, frasi brevi, adatto a un atto amministrativo. Cita le norme con precisione.
7. Lo schema di riordino del CAD (AG 476) prevede un **modello standard AgID**: quando esisterà, adegua la struttura a quel modello mantenendo i contenuti richiesti qui.

## Intervista iniziale (chiedi solo ciò che manca)

1. Ente, ufficio, responsabile del procedimento e RTD coinvolto; procedimento, CIG se c'è, budget, tempi.
2. Che cosa deve fare il software (processi, utenti, volumi), requisiti **indispensabili** e **non indispensabili**, vincoli tecnici e normativi (accessibilità, interoperabilità, sicurezza, protezione dei dati).
3. Sistemi già in uso e dati da migrare; classificazione dei dati secondo ACN (ordinari, critici, strategici).
4. Soluzioni già note all'ufficio (anche proprietarie) e preventivi o listini disponibili.
5. Se vuole includere la sezione facoltativa sulla **sovranità digitale**.

## Struttura del documento da produrre

```
VALUTAZIONE COMPARATIVA DELLE SOLUZIONI SOFTWARE
ai sensi dell'art. 68 del d.lgs. 82/2005 e delle Linee guida AgID su acquisizione e riuso di software (det. 115/2019)

0. Dati del procedimento — ente, ufficio, oggetto, CIG, atto, redatto da / approvato da (ruoli), data, versione   [A1-A2]
1. Esigenze — fabbisogno; requisiti indispensabili / non indispensabili; vincoli (budget, tempi, norme)   [B1-B5]
2. Soluzioni a riuso di altre PA
   2.1 Ricerca su Developers Italia: data, chiavi, filtri, risultati (tabella con link)                      [C1-C2]
   2.2 Valutazione di ciascuna: 7 parametri LG, conformità dichiarata, STCO, Stempi, esito motivato           [C3-C5]
   2.3 Riuso collaborativo (se la soluzione è usata da almeno tre PA)                                          [C6]
3. Soluzioni open source
   3.1 Ricerca su Developers Italia, catalogo europeo EU OSS Catalogue e altre fonti (tabella con link)       [D1-D3]
   3.2 Valutazione di ciascuna: licenza OSI, stessi parametri del riuso, erogazione anche come servizio        [D4-D6]
   3.3 Motivazione specifica per ogni scarto                                                                   [D7]
4. (solo se nessuna soluzione delle sezioni 2-3 è adeguata) Accertamento dell'impossibilità                    [E1]
5. (solo dopo la sezione 4) Soluzioni proprietarie e sviluppo ex novo
   5.1 Requisiti di ammissione (5, compreso l'export gratuito e completo dei dati in formato aperto)          [E3]
   5.2 Studio di fattibilità dello sviluppo ex novo e confronto make or buy; lock-in; titolarità              [E2, E4, E5]
6. Confronto e costo complessivo
   6.1 Criteri art. 68 c. 1-bis (tabella soluzioni × criteri, pesi dichiarati prima)                          [F1, G1]
   6.2 TCO su N anni con lo stesso perimetro: licenze/canoni, servizi, infrastruttura, formazione,
       ingresso, USCITA (migrazione verso altra soluzione); fonti dei prezzi                                   [F2-F5]
   6.3 Cloud: classificazione dei dati e livello di qualifica ACN                                              [F6]
7. (facoltativa) Sovranità digitale — localizzazione, giurisdizione, accessi extra-UE, chiavi, exit,
   apertura, filiera, continuità, livello SEAL                                                                 [H1-H9]
8. Decisione e motivazione — soluzione scelta; se proprietaria, motivazione ex art. 68 c. 1-ter             [G2]
9. Obblighi successivi — titolarità, rilascio in licenza aperta e publiccode.yml, allegati LG nella gara,
   quando rifare la valutazione, pubblicazione in Amministrazione trasparente                                 [G3-G5, A4-A5]
Allegati — esiti delle ricerche, preventivi, calcolo del TCO
```

## Controllo finale (obbligatorio)

Prima di consegnare, produci una tabella `id requisito → dove è soddisfatto (sezione) / segnaposto aperto`. Se un requisito bloccante non è soddisfatto, **dillo in testa al documento** con un avviso evidente: il documento non è pronto.
