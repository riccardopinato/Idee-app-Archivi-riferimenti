# Piano di integrazione Flutter — CAP-0038

**NON ESEGUITO — proposta da adattare all'app.**

1. Leggere Product Bible/roadmap e fissare commit SHA del repository destinatario.
2. Cercare componenti Golden e codice equivalente già presente: riuso prima di duplicazione.
3. Definire piccolo adattatore per **PDF Pocket Tools packaging standalone** sui modelli e servizi canonici, senza imporre nuovo stack o un secondo database.
4. Verificare licenze e impatto di SDK, modelli, storage, rete, permessi; local-first e consenso dove previsti.
5. Creare una UI coerente con il progetto, con preview, errore comprensibile e rollback dei dati.
6. Eseguire analyze, unit/widget test, build, dimensione APK e QA device se richiesto.

## Vincoli dal registro

Non creare secondo motore per packaging

**Non dichiarare codice pronto o piattaforma supportata senza sorgente e test.**

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): PDF-Pocket-Tools: 80% → 70%.
- Motivazione: PDF Pocket Tools standalone sovrappone PDF Unifier già avanzato e vicino alla pubblicazione; rinviare packaging, riutilizzare motore senza fork. Fonte esatta live non accessibile / repository alias non risolto: PDF-Pocket-Tools. Stato canonico mantenuto.
- Evidenze: https://github.com/riccardopinato/PDF-Unifier/commit/4e070adcc8c72bd681c6090cd577755e09d3233a · https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/blob/main/01-PORTAFOGLIO/AUDIT_OPPORTUNITA_2026-10-30.md
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
