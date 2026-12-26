# CAP-0159 — Clustering spaziale privacy-safe per ricordi e POI

1. Risolvere la Product Bible e lo SHA dei repo app al momento dell'implementazione.
2. Selezionare la piu piccola fonte Golden E3 pertinenti, senza promuovere l'intero motore in automatico.
3. Adapter puro Dart (o Kotlin nativo se richiesto) per GEO_GEOMETRY; nessuna rete o modello predefinito.
4. Data filtering e ACL prima degli algoritmi; no source mutation e idempotenza per conferme ripetute.
5. Test proprietà/determinismo e negative/fuzz; analisi Dart/Flutter, CI exact-head, hardware se coinvolti sensori/batteria.
6. E3 donor dopo direct tests+CI; E5 solo dopo consumer indipendente e prove scope.

GATE: Antimeridiano/poli, GPS nullo/non finito, raggio geodesico, permesso luoghi condivisi, dati privati non esportabili per default.

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): CamperBoss: 82% → 86%.
- Motivazione: Wonderlog clustering geografico e ricostruzione foto→tappe già testati ma la CAP completa richiede privacy/ACL e geodesia ai bordi; Camper POI usa bucket e centroid facile da riusare, non validato su confini. Anna aggrega luoghi memoria, non tutto privacy-safe spaziale; TrailPath CI rosso. Rialzo ease solo delta Camper, nessun full promotion.
- Evidenze: https://github.com/riccardopinato/Wonderlog/blob/4d507d298c187fa35e223c498f70db37a0abf189/flutter/lib/features/map_memories/domain/map_cluster_engine.dart · https://github.com/riccardopinato/Wonderlog/blob/4d507d298c187fa35e223c498f70db37a0abf189/flutter/lib/features/smart_journey/domain/geo_photo_clusterer.dart · https://github.com/riccardopinato/Wonderlog/blob/4d507d298c187fa35e223c498f70db37a0abf189/flutter/test/smart_journey_engine_test.dart · https://github.com/riccardopinato/Wonderlog/actions/runs/51897159022 · https://github.com/riccardopinato/CamperBoss/blob/fe3b10d435e120cc952a90cd6bc06c66b6b2521a/lib/features/map/domain/maplibre_poi_clusterer.dart · https://github.com/riccardopinato/Agenda-per-Anna/blob/427306b2637f040dd343b56d9ae738a6a15bb5e8/lib/src/search_connections_domain.dart · https://github.com/riccardopinato/TrailPath/commit/ab46b2738623f525d94a46f8cb51c313c43df196
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
