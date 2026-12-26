# CAP-0162 — Piano integrazione Flutter

1. Leggere Product Bible e roadmap attuali. Lo stato PROPOSTA non autorizza implementazione.
2. Audit dell'owner canonico e delle CAP parent: CAP-0013, CAP-0112, CAP-0098.
3. Definire DTO, puro Dart adapter ove possibile; permessi/API native solo con gate esplicito.
4. Filtrare ACL e revision prima di calcoli, export, notifiche o suggerimenti.
5. Implementare preview, conferma, idempotenza, errori/undo e rollback.
6. Test unitari e di integrazione; CI exact-head e QA reale device/provider se pertinente.
7. Misurare differenza dimensione APK, RAM, batteria e latenza prima di adottare dipendenze.

Gate: Riconciliare con Knowledge Graph e link stabili già implementati

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): Notes-Ecosistema: 70% → 78%.
- Motivazione: StableLinks e KnowledgeGraph sono fondazioni verificabili; delta è UX wikilink e rename/repair atomica, non nuovo grafo. Incremento ease moderato, senza provare backlink completi.
- Evidenze: https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/blob/d60c2e37b051bbb0846f0e438d937ff99a850de1/12-CAPABILITY-E-IMPLEMENTAZIONI/REGISTRO_CAPABILITY/CAP-0162.md · https://github.com/riccardopinato/Notes-Ecosistema/blob/0e201bd7ddbd36bfd13af9f23734dff5d2046370/flutter_app/lib/src/domain/stable_links.dart · https://github.com/riccardopinato/Notes-Ecosistema/blob/0e201bd7ddbd36bfd13af9f23734dff5d2046370/flutter_app/lib/src/domain/knowledge_graph.dart
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
