# CAP-0183 — Piano integrazione Flutter

1. Leggere Product Bible e roadmap attuali. Lo stato PROPOSTA non autorizza implementazione.
2. Audit dell'owner canonico e delle CAP parent: CAP-0145, CAP-0096, CAP-0101.
3. Definire DTO, puro Dart adapter ove possibile; permessi/API native solo con gate esplicito.
4. Filtrare ACL e revision prima di calcoli, export, notifiche o suggerimenti.
5. Implementare preview, conferma, idempotenza, errori/undo e rollback.
6. Test unitari e di integrazione; CI exact-head e QA reale device/provider se pertinente.
7. Misurare differenza dimensione APK, RAM, batteria e latenza prima di adottare dipendenze.

Gate: Opt-in, nessuna pressione/comportamento patologizzante

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): FocuSense: 70% → 80%.
- Motivazione: FocuSense ha vero GamificationEngine per sessioni, XP e badge, non premi task generici o controllo opt-in provato. Riutilizzare solo delta volontario di sessioni/task; Notes resta proposta in HOLD.
- Evidenze: https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/blob/d60c2e37b051bbb0846f0e438d937ff99a850de1/12-CAPABILITY-E-IMPLEMENTAZIONI/REGISTRO_CAPABILITY/CAP-0183.md · https://github.com/riccardopinato/FocuSense/blob/859542aec524a059a8df3dad6078874d65bfad96/app/src/main/java/com/utilitylab/focussense/domain/GamificationEngine.kt · https://github.com/riccardopinato/FocuSense/blob/859542aec524a059a8df3dad6078874d65bfad96/app/src/main/java/com/utilitylab/focussense/domain/GamificationModels.kt
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
