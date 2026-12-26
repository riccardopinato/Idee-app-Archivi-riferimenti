# Piano di integrazione Flutter — CAP-0026

**NON ESEGUITO — proposta da adattare all'app.**

1. Leggere Product Bible/roadmap e fissare commit SHA del repository destinatario.
2. Cercare componenti Golden e codice equivalente già presente: riuso prima di duplicazione.
3. Definire piccolo adattatore per **Sound feedback semantico opzionale** sui modelli e servizi canonici, senza imporre nuovo stack o un secondo database.
4. Verificare licenze e impatto di SDK, modelli, storage, rete, permessi; local-first e consenso dove previsti.
5. Creare una UI coerente con il progetto, con preview, errore comprensibile e rollback dei dati.
6. Eseguire analyze, unit/widget test, build, dimensione APK e QA device se richiesto.

## Vincoli dal registro

Controllare silent mode e opzioni accessibilita

**Non dichiarare codice pronto o piattaforma supportata senza sorgente e test.**

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): FocuSense: 80% → 70%.
- Motivazione: Feedback sonoro opzionale non blocca release; Design sound pack esiste; FocuSense può aggiungere suoni solo con controllo accessibilità e silent mode; Battery Guard HOLD.
- Evidenze: https://github.com/riccardopinato/Design-App/commit/898096fc952cfaa5cfa450f9c844ef9fe48ed864 · https://github.com/riccardopinato/FocuSense/commit/859542aec524a059a8df3dad6078874d65bfad96 · https://github.com/riccardopinato/Battery_Guard/commit/ea92ff874210239c69417ec9e0f6a91673092f47 · https://github.com/riccardopinato/Design-App/blob/898096fc952cfaa5cfa450f9c844ef9fe48ed864/packs/sound/adapters/flutter/lib/src/semantic_sound.dart · https://github.com/riccardopinato/Design-App/blob/main/registry/DESIGN_REGISTRY.yaml
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
