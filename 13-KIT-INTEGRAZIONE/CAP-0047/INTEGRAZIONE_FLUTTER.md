# Piano di integrazione Flutter — CAP-0047

**NON ESEGUITO — proposta da adattare all'app.**

1. Leggere Product Bible/roadmap e fissare commit SHA del repository destinatario.
2. Cercare componenti Golden e codice equivalente già presente: riuso prima di duplicazione.
3. Definire piccolo adattatore per **POI offline versionati e provenienza** sui modelli e servizi canonici, senza imporre nuovo stack o un secondo database.
4. Verificare licenze e impatto di SDK, modelli, storage, rete, permessi; local-first e consenso dove previsti.
5. Creare una UI coerente con il progetto, con preview, errore comprensibile e rollback dei dati.
6. Eseguire analyze, unit/widget test, build, dimensione APK e QA device se richiesto.

## Vincoli dal registro

Licenze ODbL provider e freshness; non scaricare tile pubblici

**Non dichiarare codice pronto o piattaforma supportata senza sorgente e test.**

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): CamperBoss: 60% → 70%.
- Motivazione: CamperBoss ha catalogo con manifest remoto/cache, stato pacchetti e metadati obbligatori region/license/attribution. Integrazione incrementale più semplice, ma provider/licenze e dati reali restano blocchi, TrailPath/Wonderlog non verificati per questa feature.
- Evidenze: https://github.com/riccardopinato/CamperBoss/blob/fe3b10d435e120cc952a90cd6bc06c66b6b2521a/lib/core/services/poi_catalog_service.dart
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
