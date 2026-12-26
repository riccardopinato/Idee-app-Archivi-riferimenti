# Piano di integrazione Flutter — CAP-0052

**NON ESEGUITO — proposta da adattare all'app.**

1. Leggere Product Bible/roadmap e fissare commit SHA del repository destinatario.
2. Cercare componenti Golden e codice equivalente già presente: riuso prima di duplicazione.
3. Definire piccolo adattatore per **Meteo contestuale finestre outdoor** sui modelli e servizi canonici, senza imporre nuovo stack o un secondo database.
4. Verificare licenze e impatto di SDK, modelli, storage, rete, permessi; local-first e consenso dove previsti.
5. Creare una UI coerente con il progetto, con preview, errore comprensibile e rollback dei dati.
6. Eseguire analyze, unit/widget test, build, dimensione APK e QA device se richiesto.

## Vincoli dal registro

API gratuita meteo non commerciale non usare con Ads

**Non dichiarare codice pronto o piattaforma supportata senza sorgente e test.**

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): CamperBoss: 75% → 60%.
- Motivazione: CamperBoss WeatherService richiede coordinate reali ed endpoint commerciale configurato; senza provider fallisce esplicitamente. Abbassare fattibilità CAP e facilità CamperBoss, nessuna stima di licenza per TrailPath/foto/GrillBoss.
- Evidenze: https://github.com/riccardopinato/CamperBoss/blob/fe3b10d435e120cc952a90cd6bc06c66b6b2521a/lib/core/services/weather_service.dart
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
