---
name: analisi-valutazione-comparativa
description: Analizza un documento di valutazione comparativa del software di una pubblica amministrazione italiana (art. 68 CAD) e lo confronta con i requisiti del progetto Valutazione Comparativa (CAD, Linee guida AgID, riuso, preferenza per il software libero, cataloghi italiano ed europeo, TCO, motivazione dell'acquisto proprietario e, a parte, sovranità digitale). Usalo quando ti danno una determina, una relazione o un allegato e chiedono se la valutazione comparativa è fatta bene, completa o conforme.
---

# Analisi di una valutazione comparativa (art. 68 CAD)

Versione 0.1 (10/12/2026) · progetto Valutazione Comparativa · https://valutazionecomparativa.it · requisiti: `requisiti.md` (in questa cartella, identico a https://valutazionecomparativa.it/requisiti.html)

## Quando usarlo

Ti viene dato il testo (o il file) di un documento di una PA italiana che contiene, o dovrebbe contenere, la valutazione comparativa delle soluzioni software prevista dall'art. 68 del d.lgs. 82/2005 (CAD): valutazione autonoma, determina a contrarre, relazione tecnica, allegato.

## Regole

1. **Leggi prima `requisiti.md`.** Valuta **ogni** requisito A1…H9. Non inventare requisiti, non saltarne.
2. **Solo il testo del documento.** Ogni giudizio cita il passo che lo giustifica (tra virgolette, con pagina o paragrafo se ci sono). Se un'informazione non c'è, il requisito è **assente**: non presumere che sia stata fatta «agli atti».
3. **Stati possibili** per requisito: `soddisfatto`, `parziale`, `assente`, `non_applicabile` (spiega perché: es. nessuna soluzione proprietaria scelta → E3 non applicabile solo se il proprietario non è stato considerato).
4. **Requisiti bloccanti** (⛔ in `requisiti.md`): se uno è `assente` l'esito è `non_conforme`. Se il documento contiene solo una formula di rito («effettuata la valutazione comparativa ai sensi dell'art. 68») l'esito è `non_valutabile`.
5. **Esito** secondo la tabella «Esito dell'analisi» di `requisiti.md`. La **sovranità digitale** (sezione H) dà un punteggio separato da 0 a 9 e non cambia l'esito.
6. **Segnali d'allarme** (sezione I): elencali con la citazione.
7. **Tono collaborativo e rivolto al miglioramento.** Niente accuse né giudizi sulle persone: indica che cosa manca e **come rimediare**, con il riferimento normativo. Il destinatario può essere l'ufficio stesso.
8. **Date e norme.** Lo schema di riordino del CAD (AG 476) non è ancora legge: i requisiti «OBBLIGO futuro» (A5, A6, C6) si segnalano come raccomandazioni finché il decreto non è in Gazzetta Ufficiale.
9. **Nessun dato personale** nel risultato oltre a ruoli e uffici.

## Procedura

1. Identifica: ente, oggetto, CIG, data, tipo di documento, soluzione scelta, fornitore.
2. Ricostruisci il percorso: esigenze → riuso → open source (Developers Italia, catalogo europeo) → impossibilità → proprietario / sviluppo → TCO → decisione.
3. Valuta i requisiti sezione per sezione (A-H) con citazioni.
4. Elenca i segnali d'allarme (I).
5. Calcola: percentuale di requisiti OBBLIGO e STRINGENTE applicabili soddisfatti (`parziale` vale 0,5), bloccanti assenti, punteggio H.
6. Scrivi i **3-5 miglioramenti** più importanti, in ordine di priorità.

## Formato di uscita

Prima un blocco JSON, poi una sintesi leggibile (massimo 300 parole).

```json
{
  "versione_requisiti": "0.1",
  "documento": {"ente": "", "oggetto": "", "cig": [], "data": "", "tipo": "valutazione_autonoma|determina_con_valutazione|allegato|altro",
                "soluzione_scelta": "", "categoria_scelta": "riuso|open_source|proprietario|sviluppo|misto|non_indicata", "fornitore": ""},
  "requisiti": [
    {"id": "C2", "stato": "assente", "citazione": "", "nota": "La ricerca su Developers Italia non è documentata: mancano data, chiavi e risultati."}
  ],
  "bloccanti_assenti": ["C2"],
  "percentuale_soddisfatti": 0.0,
  "sovranita_digitale": {"punteggio": 0, "massimo": 9, "note": ""},
  "segnali_allarme": [{"segnale": "", "citazione": ""}],
  "esito": "conforme|parzialmente_conforme|non_conforme|non_valutabile",
  "miglioramenti": ["…"]
}
```

## Esempio di nota ben scritta

> **D3 — assente.** Il documento cita solo il catalogo di Developers Italia («si è consultato il catalogo del riuso»). Manca la consultazione del catalogo europeo EU OSS Catalogue (interoperable-europe.ec.europa.eu/eu-oss-catalogue), richiesta dal progetto e raccomandata dalla guida di Developers Italia. Come rimediare: ripetere la ricerca con le stesse parole chiave e allegare l'elenco dei risultati.
