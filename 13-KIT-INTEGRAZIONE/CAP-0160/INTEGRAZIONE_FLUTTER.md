# CAP-0160 — Estrazione TF-IDF di parole chiave e tag suggeriti

1. Risolvere la Product Bible e lo SHA dei repo app al momento dell'implementazione.
2. Selezionare la piu piccola fonte Golden E3 pertinenti, senza promuovere l'intero motore in automatico.
3. Adapter puro Dart (o Kotlin nativo se richiesto) per LEXICAL_TEXT; nessuna rete o modello predefinito.
4. Data filtering e ACL prima degli algoritmi; no source mutation e idempotenza per conferme ripetute.
5. Test proprietà/determinismo e negative/fuzz; analisi Dart/Flutter, CI exact-head, hardware se coinvolti sensori/batteria.
6. E3 donor dopo direct tests+CI; E5 solo dopo consumer indipendente e prove scope.

GATE: Tokenizzazione IT/EN/ES/FR/DE/PT, stopwords, IDF stabile, shared ACL, gestione corpus piccolo, preview prima di tag writer.

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): PDF-Unifier: 74% → 78%.
- Motivazione: Anna CAP-0160 sparse TF-IDF locale e guardia account/stale write, preview, limiti 512, test 5000, cinque lingue e CI esatta. CI exact-main per un sottoinsieme di cinque lingue; DE e intero scope non qualificati, nessuna prova mobile device. Notes SOURCE_REPORTED non promosso; Wonderlog/PDF possono riusare algoritmo puro con corpus locale e opt-in. PR sorgente originale #245 merged verificata; mantenere stato canonico storico per contratto A4/A43/registri e test; evidenza CI corrente solo in ledger, da riconciliare in una separata revisione di ammissione.
- Evidenze: https://github.com/riccardopinato/Agenda-per-Anna/blob/427306b2637f040dd343b56d9ae738a6a15bb5e8/lib/src/cap0160_offline_tags.dart · https://github.com/riccardopinato/Agenda-per-Anna/blob/427306b2637f040dd343b56d9ae738a6a15bb5e8/test/cap0160_offline_tags_test.dart · https://github.com/riccardopinato/Agenda-per-Anna/actions/runs/51897293145 · https://github.com/riccardopinato/Notes-Ecosistema/commit/0e201bd7ddbd36bfd13af9f23734dff5d2046370 · https://github.com/riccardopinato/Wonderlog/blob/4d507d298c187fa35e223c498f70db37a0abf189/flutter/lib/features/search/domain/hybrid_search.dart · https://github.com/riccardopinato/PDF-Unifier/blob/4e070adcc8c72bd681c6090cd577755e09d3233a/app/src/main/java/com/example/PdfTextExtraction.kt · https://github.com/riccardopinato/Agenda-per-Anna/pull/245
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
