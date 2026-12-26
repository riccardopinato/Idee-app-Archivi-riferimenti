# Piano di integrazione Flutter — CAP-0145

**NON ESEGUITO / SOLO CANDIDATO.**

1. Fissare nuovo SHA di Anna's Diary, Product Bible e roadmap; non sbloccare Privacy #215.
2. Ispezionare `lib/src/planner_views.dart` e i servizi/schermate collegati; verificare realmente lo spazio di riuso.
3. Definire contratto dati piccolo e idempotente: Griglia locale per eventi/diario/task esistenti; eventuale mood/gratitudine solo con input esplicito e consenso.
4. Collegare flusso ai dati e servizi canonici: Derived view su store canonico di diario e task, nessun nuovo profiler né IA e nessuna telemetria obbligatoria.
5. Nessuna UI/billing/cloud/pubblicazione prima di approvazione specifica. Se native/privacy, progetto separato e gate fisici.
6. Flutter analyze, unit/widget test, exact-head CI, backup/regressione, APK firmato e QA OS secondo ambito reale.

## Blocco

No health/diagnostic claims, no dati ciclo/Vault in UI ordinaria, no esempi +40% spacciati per risultati; test missingness e permessi.

Non qualificare la proposta come donor copy-ready o asserire Device PASS.

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): FocuSense: 55% → 65%.
- Motivazione: Anna implementa heatmap privata delle sole memorie autorizzate con test esatto; non provato il contratto completo attività/abitudini/missingness; FocuSense ha TemporalInsights e Heatmap UI ma CI corrente in corso. Non espandere a inferenze salute/abitudini automatiche. PR sorgente originale #231 merged verificata; mantenere stato canonico storico per contratto A4/A43/registri e test; evidenza CI corrente solo in ledger, da riconciliare in una separata revisione di ammissione. Revisione indipendente: Private memories only, not the full activities/habits or missingness contract.
- Evidenze: https://github.com/riccardopinato/Agenda-per-Anna/blob/427306b2637f040dd343b56d9ae738a6a15bb5e8/lib/src/diary/diary_memories.dart · https://github.com/riccardopinato/Agenda-per-Anna/blob/427306b2637f040dd343b56d9ae738a6a15bb5e8/docs/CAP0145_CAP0101_LOCAL_INSIGHTS_20261104.md · https://github.com/riccardopinato/Agenda-per-Anna/blob/427306b2637f040dd343b56d9ae738a6a15bb5e8/test/cap0145_cap0101_private_insights_test.dart · https://github.com/riccardopinato/Agenda-per-Anna/actions/runs/51897293145 · https://github.com/riccardopinato/FocuSense/blob/859542aec524a059a8df3dad6078874d65bfad96/app/src/main/java/com/utilitylab/focussense/domain/TemporalInsights.kt · https://github.com/riccardopinato/FocuSense/blob/859542aec524a059a8df3dad6078874d65bfad96/app/src/test/java/com/utilitylab/focussense/domain/TemporalInsightsTest.kt · https://github.com/riccardopinato/Notes-Ecosistema/commit/0e201bd7ddbd36bfd13af9f23734dff5d2046370 · https://github.com/riccardopinato/Agenda-per-Anna/pull/231
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
