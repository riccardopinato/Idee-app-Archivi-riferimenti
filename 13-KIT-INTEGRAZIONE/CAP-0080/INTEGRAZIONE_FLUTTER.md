# Piano di integrazione Flutter — CAP-0080

**NON ESEGUITO — proposta da adattare all'app.**

1. Leggere Product Bible/roadmap e fissare commit SHA del repository destinatario.
2. Cercare componenti Golden e codice equivalente già presente: riuso prima di duplicazione.
3. Definire piccolo adattatore per **Document expiry and asset passport** sui modelli e servizi canonici, senza imporre nuovo stack o un secondo database.
4. Verificare licenze e impatto di SDK, modelli, storage, rete, permessi; local-first e consenso dove previsti.
5. Creare una UI coerente con il progetto, con preview, errore comprensibile e rollback dei dati.
6. Eseguire analyze, unit/widget test, build, dimensione APK e QA device se richiesto.

## Vincoli dal registro

Non includere segreti/identita in archivio condiviso

**Non dichiarare codice pronto o piattaforma supportata senza sorgente e test.**

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): CamperBoss: 80% → 85%.
- Motivazione: CamperBoss VehicleDocument contiene issue/expiry date e attachment per documento, MaintenanceRecord contiene due date e mileage; base riutilizzabile per passport/expiry, serve UX e reminder integrati e prova reale. Notes/HomeAssets non duplicare documenti. Revisione indipendente: Retain evidence strength: partial consumer foundation only.
- Evidenze: https://github.com/riccardopinato/CamperBoss/blob/fe3b10d435e120cc952a90cd6bc06c66b6b2521a/lib/data/models/vehicle_document.dart · https://github.com/riccardopinato/CamperBoss/blob/fe3b10d435e120cc952a90cd6bc06c66b6b2521a/lib/data/models/maintenance_record.dart
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
