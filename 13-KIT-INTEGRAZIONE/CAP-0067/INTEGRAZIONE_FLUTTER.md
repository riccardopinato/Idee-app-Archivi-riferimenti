# Piano di integrazione Flutter — CAP-0067

**NON ESEGUITO — proposta da adattare all'app.**

1. Leggere Product Bible/roadmap e fissare commit SHA del repository destinatario.
2. Cercare componenti Golden e codice equivalente già presente: riuso prima di duplicazione.
3. Definire piccolo adattatore per **Release Android firmato artifact provenance** sui modelli e servizi canonici, senza imporre nuovo stack o un secondo database.
4. Verificare licenze e impatto di SDK, modelli, storage, rete, permessi; local-first e consenso dove previsti.
5. Creare una UI coerente con il progetto, con preview, errore comprensibile e rollback dei dati.
6. Eseguire analyze, unit/widget test, build, dimensione APK e QA device se richiesto.

## Vincoli dal registro

Artifact build non e device certification

**Non dichiarare codice pronto o piattaforma supportata senza sorgente e test.**

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): Battery_Guard: 83% → 60%.
- Motivazione: Firma/artifact provenance massimo valore publication, ma D5 Battery Guard e protezioni vault privato non applicabili nel piano attuale; evidence source non basta a certificare distribuzione. Separare le build QA già isolate dal commercial signing, abbassare fattibilità e ease Battery Guard; nessun costo.
- Evidenze: https://github.com/riccardopinato/Battery_Guard/commit/ea92ff874210239c69417ec9e0f6a91673092f47 · https://github.com/riccardopinato/AppLab/blob/422f70976c2003467feabbef8797ec5e44014e12/scripts/x10_signed_release_provenance.py · https://github.com/riccardopinato/FocuSense/pull/13
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
