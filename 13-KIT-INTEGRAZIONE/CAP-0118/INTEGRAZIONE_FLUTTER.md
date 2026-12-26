# Piano di integrazione Flutter — CAP-0118

**NON ESEGUITO — proposta da adattare all'app.**

1. Leggere Product Bible/roadmap e fissare commit SHA del repository destinatario.
2. Cercare componenti Golden e codice equivalente già presente: riuso prima di duplicazione.
3. Definire piccolo adattatore per **Confronto versioni documento e differenze verificabili** sui modelli e servizi canonici, senza imporre nuovo stack o un secondo database.
4. Verificare licenze e impatto di SDK, modelli, storage, rete, permessi; local-first e consenso dove previsti.
5. Creare una UI coerente con il progetto, con preview, errore comprensibile e rollback dei dati.
6. Eseguire analyze, unit/widget test, build, dimensione APK e QA device se richiesto.

## Vincoli dal registro

Il thread spiega diff testuale/semantico, non fornisce un'app donor: pattern di riferimento; attenzione a OCR e riconciliazione pagine. Verificare architettura e licensing nel Product Bible prima di integrare.

**Non dichiarare codice pronto o piattaforma supportata senza sorgente e test.**

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): PDF-Unifier: 85% → 90%.
- Motivazione: PDF Unifier ha estrazione testo bounded e salvataggio verificato: confronto testuale estratto è fattibile senza cloud, ma OCR/scansioni e confronto visuale restano distinti. Notes HOLD; proposta per PDF dopo release freeze.
- Evidenze: https://github.com/riccardopinato/PDF-Unifier/blob/4e070adcc8c72bd681c6090cd577755e09d3233a/app/src/main/java/com/example/PdfTextExtraction.kt · https://github.com/riccardopinato/PDF-Unifier/blob/4e070adcc8c72bd681c6090cd577755e09d3233a/app/src/main/java/com/example/PdfEngine.kt · https://github.com/riccardopinato/PDF-Unifier/actions/runs/51935070308 · https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/blob/d60c2e37b051bbb0846f0e438d937ff99a850de1/12-CAPABILITY-E-IMPLEMENTAZIONI/REGISTRO_CAPABILITY/CAP-0118.md
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
