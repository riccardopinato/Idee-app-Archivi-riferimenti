# CAP-0171 — Piano integrazione Flutter

1. Leggere Product Bible e roadmap attuali. Lo stato PROPOSTA non autorizza implementazione.
2. Audit dell'owner canonico e delle CAP parent: CAP-0096, CAP-0004, CAP-0144.
3. Definire DTO, puro Dart adapter ove possibile; permessi/API native solo con gate esplicito.
4. Filtrare ACL e revision prima di calcoli, export, notifiche o suggerimenti.
5. Implementare preview, conferma, idempotenza, errori/undo e rollback.
6. Test unitari e di integrazione; CI exact-head e QA reale device/provider se pertinente.
7. Misurare differenza dimensione APK, RAM, batteria e latenza prima di adottare dipendenze.

Gate: DST e salti calendario; nessun reminder doppio

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): Agenda-per-Anna: 70% → 80%.
- Motivazione: Anna recurrenceDateForRule clippa mesi/anni e createRecurringSeries persiste atomicamente prima di reminder; resta da progettare regola relativa al completamento e regressioni. Notes gate distinto non rivalutato numericamente.
- Evidenze: https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/blob/d60c2e37b051bbb0846f0e438d937ff99a850de1/12-CAPABILITY-E-IMPLEMENTAZIONI/REGISTRO_CAPABILITY/CAP-0171.md · https://github.com/riccardopinato/Agenda-per-Anna/blob/427306b2637f040dd343b56d9ae738a6a15bb5e8/lib/src/recurring_life_domain.dart · https://github.com/riccardopinato/Notes-Ecosistema/blob/0e201bd7ddbd36bfd13af9f23734dff5d2046370/flutter_app/lib/src/domain/planner.dart
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
