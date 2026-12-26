# CAP-0151 — Riassunti estrattivi di note con TextRank e citazioni

1. Risolvere la Product Bible e lo SHA dei repo app al momento dell'implementazione.
2. Selezionare la piu piccola fonte Golden E3 pertinenti, senza promuovere l'intero motore in automatico.
3. Adapter puro Dart (o Kotlin nativo se richiesto) per LEXICAL_TEXT; nessuna rete o modello predefinito.
4. Data filtering e ACL prima degli algoritmi; no source mutation e idempotenza per conferme ripetute.
5. Test proprietà/determinismo e negative/fuzz; analisi Dart/Flutter, CI exact-head, hardware se coinvolti sensori/batteria.
6. E3 donor dopo direct tests+CI; E5 solo dopo consumer indipendente e prove scope.

GATE: Segmentazione multilingua, citazioni/negazioni, source-revision, test di frasi non inventate, fallback a estratto lineare.

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): PDF-Unifier: 64% → 68%.
- Motivazione: Anna ha estratti deterministici con citazioni esatte e scope autorizzato; non TextRank dimostrato. PDF extraction bounded rende il riuso reference TextRank più fattibile ma segmentazione/rights/precisione restano gate. Wonderlog e Notes non promossi. Revisione indipendente: Retain evidence strength: partial consumer foundation only.
- Evidenze: https://github.com/riccardopinato/Agenda-per-Anna/blob/427306b2637f040dd343b56d9ae738a6a15bb5e8/lib/src/memory_extractive_summary.dart · https://github.com/riccardopinato/PDF-Unifier/blob/4e070adcc8c72bd681c6090cd577755e09d3233a/app/src/main/java/com/example/PdfTextExtraction.kt · https://github.com/riccardopinato/Wonderlog/commit/4d507d298c187fa35e223c498f70db37a0abf189 · https://github.com/riccardopinato/Notes-Ecosistema/commit/0e201bd7ddbd36bfd13af9f23734dff5d2046370
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
