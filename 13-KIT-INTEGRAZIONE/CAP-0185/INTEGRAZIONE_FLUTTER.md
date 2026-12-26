# CAP-0185 — Piano integrazione Flutter

1. Leggere Product Bible e roadmap attuali. Lo stato PROPOSTA non autorizza implementazione.
2. Audit dell'owner canonico e delle CAP parent: CAP-0100, CAP-0028, CAP-0018.
3. Definire DTO, puro Dart adapter ove possibile; permessi/API native solo con gate esplicito.
4. Filtrare ACL e revision prima di calcoli, export, notifiche o suggerimenti.
5. Implementare preview, conferma, idempotenza, errori/undo e rollback.
6. Test unitari e di integrazione; CI exact-head e QA reale device/provider se pertinente.
7. Misurare differenza dimensione APK, RAM, batteria e latenza prima di adottare dipendenze.

Gate: Notes 0.54 ha Workflow Automations; evitare doppio motore

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): Notes-Ecosistema: 67% → 80%.
- Motivazione: WorkflowAutomation domain, controller e UI presenti su Notes main: trigger itemCreated/taskCompleted/itemUpdated, regole validate e azioni tipizzate, test dedicato. Preview esplicita reason/undo non verificata. Sviluppare solo delta quando Notes HOLD rimosso; facilità stimata 80, nessuno stato completo. Revisione indipendente: Real typed rule base but preview/confirm/undo not demonstrated.
- Evidenze: https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/blob/d60c2e37b051bbb0846f0e438d937ff99a850de1/12-CAPABILITY-E-IMPLEMENTAZIONI/REGISTRO_CAPABILITY/CAP-0185.md · https://github.com/riccardopinato/Notes-Ecosistema/blob/0e201bd7ddbd36bfd13af9f23734dff5d2046370/flutter_app/lib/src/domain/workflow_automation.dart · https://github.com/riccardopinato/Notes-Ecosistema/blob/0e201bd7ddbd36bfd13af9f23734dff5d2046370/flutter_app/lib/src/state/workflow_automation_controller.dart · https://github.com/riccardopinato/Notes-Ecosistema/blob/0e201bd7ddbd36bfd13af9f23734dff5d2046370/flutter_app/test/workflow_automation_test.dart
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
