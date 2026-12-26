# Piano di integrazione Flutter — CAP-0109

**NON ESEGUITO — proposta da adattare all'app.**

1. Leggere Product Bible/roadmap e fissare commit SHA del repository destinatario.
2. Cercare componenti Golden e codice equivalente già presente: riuso prima di duplicazione.
3. Definire piccolo adattatore per **Sessioni Focus/Pomodoro collegate a note e protezione opzionale** sui modelli e servizi canonici, senza imporre nuovo stack o un secondo database.
4. Verificare licenze e impatto di SDK, modelli, storage, rete, permessi; local-first e consenso dove previsti.
5. Creare una UI coerente con il progetto, con preview, errore comprensibile e rollback dei dati.
6. Eseguire analyze, unit/widget test, build, dimensione APK e QA device se richiesto.

## Vincoli dal registro

Riutilizzare eventuali timer FocusSense prima del codice; persistenza dopo app pause, gestione lifecycle e background Android, DND soltanto con permesso/azione esplicita; non promettere blocco siti.

**Non dichiarare codice pronto o piattaforma supportata senza sorgente e test.**

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): FocuSense: 95% → 70%; Notes-Ecosistema: 95% → 90%.
- Motivazione: Notes FocusSessionScreen già persiste timer per note ID, non duplicare; FocuSense ha session service, non link note esterne: focus/pausa + collegamento esplicito richiede integrazione e prova lifecycle. Priorità solo delta FocuSense post-release gate, Notes HOLD.
- Evidenze: https://github.com/riccardopinato/Notes-Ecosistema/blob/0e201bd7ddbd36bfd13af9f23734dff5d2046370/flutter_app/lib/src/screens/focus_screen.dart · https://github.com/riccardopinato/Notes-Ecosistema/blob/0e201bd7ddbd36bfd13af9f23734dff5d2046370/flutter_app/lib/src/domain/focus.dart · https://github.com/riccardopinato/FocuSense/blob/859542aec524a059a8df3dad6078874d65bfad96/app/src/main/java/com/utilitylab/focussense/service/FocusSessionService.kt · https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/blob/d60c2e37b051bbb0846f0e438d937ff99a850de1/12-CAPABILITY-E-IMPLEMENTAZIONI/REGISTRO_CAPABILITY/CAP-0109.md
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
