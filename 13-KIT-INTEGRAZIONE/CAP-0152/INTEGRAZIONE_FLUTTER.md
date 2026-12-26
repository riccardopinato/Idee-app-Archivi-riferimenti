# CAP-0152 — Ricerca fuzzy offline per refusi e alias

1. Risolvere la Product Bible e lo SHA dei repo app al momento dell'implementazione.
2. Selezionare la piu piccola fonte Golden E3 pertinenti, senza promuovere l'intero motore in automatico.
3. Adapter puro Dart (o Kotlin nativo se richiesto) per LEXICAL_TEXT; nessuna rete o modello predefinito.
4. Data filtering e ACL prima degli algoritmi; no source mutation e idempotenza per conferme ripetute.
5. Test proprietà/determinismo e negative/fuzz; analisi Dart/Flutter, CI exact-head, hardware se coinvolti sensori/batteria.
6. E3 donor dopo direct tests+CI; E5 solo dopo consumer indipendente e prove scope.

GATE: Top-K bounded, grapheme, token di 1 carattere, soglie false-match, 500/5000 record e nessuna fuga da Shared Spaces.

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): Wonderlog: 88% → 90%.
- Motivazione: Anna bounded typo fallback dopo ricerca esatta, filtro per scope, test 5000 righe e CI esatto: CI exact-main sul fallback dei titoli agenda; non stato CI_VERIFIED dell’intera CAP. Wonderlog motore ibrido e ricerca parziale già esistono ma non Levenshtein; aggiungere solo delta refusi. PDF ricerca testuale ha gate canExtractContent e non fuzzy; Notes SOURCE_REPORTED non promosso. PR sorgente originale #229 merged verificata; mantenere stato canonico storico per contratto A4/A43/registri e test; evidenza CI corrente solo in ledger, da riconciliare in una separata revisione di ammissione.
- Evidenze: https://github.com/riccardopinato/Agenda-per-Anna/blob/427306b2637f040dd343b56d9ae738a6a15bb5e8/lib/src/approved_search_policy.dart · https://github.com/riccardopinato/Agenda-per-Anna/blob/427306b2637f040dd343b56d9ae738a6a15bb5e8/test/cap0152_fuzzy_fallback_test.dart · https://github.com/riccardopinato/Agenda-per-Anna/actions/runs/51897293145 · https://github.com/riccardopinato/Wonderlog/blob/4d507d298c187fa35e223c498f70db37a0abf189/flutter/lib/features/search/domain/search_engine.dart · https://github.com/riccardopinato/Wonderlog/blob/4d507d298c187fa35e223c498f70db37a0abf189/flutter/lib/features/search/domain/hybrid_search.dart · https://github.com/riccardopinato/Wonderlog/actions/runs/51897159022 · https://github.com/riccardopinato/PDF-Unifier/blob/4e070adcc8c72bd681c6090cd577755e09d3233a/app/src/main/java/com/example/PdfTextSearch.kt · https://github.com/riccardopinato/Notes-Ecosistema/commit/0e201bd7ddbd36bfd13af9f23734dff5d2046370 · https://github.com/riccardopinato/Agenda-per-Anna/pull/229
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
