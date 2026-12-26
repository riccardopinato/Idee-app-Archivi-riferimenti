# Piano di integrazione Flutter — CAP-0010

**NON ESEGUITO — proposta da adattare all'app.**

1. Leggere Product Bible/roadmap e fissare commit SHA del repository destinatario.
2. Cercare componenti Golden e codice equivalente già presente: riuso prima di duplicazione.
3. Definire piccolo adattatore per **Ricordi Then and Now** sui modelli e servizi canonici, senza imporre nuovo stack o un secondo database.
4. Verificare licenze e impatto di SDK, modelli, storage, rete, permessi; local-first e consenso dove previsti.
5. Creare una UI coerente con il progetto, con preview, errore comprensibile e rollback dei dati.
6. Eseguire analyze, unit/widget test, build, dimensione APK e QA device se richiesto.

## Vincoli dal registro

Usare media canonici e consenso foto

**Non dichiarare codice pronto o piattaforma supportata senza sorgente e test.**

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): Wonderlog: 95% → 80%.
- Motivazione: Anna Then Now testato; Wonderlog ha base Memorie/Media e mappe, possibile delta UI temporale dopo controlli integrità, nessuna duplicazione del motore. Prova puntuale CI/PR conservata nel ledger: il validator storico A43 blocca la promozione dello stato. Non indebolire i test; nessuna duplicazione del codice.
- Evidenze: https://github.com/riccardopinato/Agenda-per-Anna/commit/427306b2637f040dd343b56d9ae738a6a15bb5e8 · https://github.com/riccardopinato/Wonderlog/commit/4d507d298c187fa35e223c498f70db37a0abf189 · https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/blob/main/01-PORTAFOGLIO/AUDIT_OPPORTUNITA_2026-10-30.md · https://github.com/riccardopinato/Agenda-per-Anna/blob/427306b2637f040dd343b56d9ae738a6a15bb5e8/lib/src/search_connections_domain.dart · https://github.com/riccardopinato/Agenda-per-Anna/blob/427306b2637f040dd343b56d9ae738a6a15bb5e8/test/v105b1_memory_map_then_now_test.dart · https://github.com/riccardopinato/Agenda-per-Anna/actions/runs/51897293145 · https://github.com/riccardopinato/Wonderlog/blob/4d507d298c187fa35e223c498f70db37a0abf189/flutter/lib/features/map_memories/application/journey_map_data_adapter.dart · https://github.com/riccardopinato/Agenda-per-Anna/pull/128
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
