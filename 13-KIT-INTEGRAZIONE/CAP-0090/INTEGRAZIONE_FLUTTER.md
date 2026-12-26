# Piano di integrazione Flutter — CAP-0090

**NON ESEGUITO — proposta da adattare all'app.**

1. Leggere Product Bible/roadmap e fissare commit SHA del repository destinatario.
2. Cercare componenti Golden e codice equivalente già presente: riuso prima di duplicazione.
3. Definire piccolo adattatore per **Controllo scope creep e dipendenze nelle PR** sui modelli e servizi canonici, senza imporre nuovo stack o un secondo database.
4. Verificare licenze e impatto di SDK, modelli, storage, rete, permessi; local-first e consenso dove previsti.
5. Creare una UI coerente con il progetto, con preview, errore comprensibile e rollback dei dati.
6. Eseguire analyze, unit/widget test, build, dimensione APK e QA device se richiesto.

## Vincoli dal registro

Verificare se AppLab copre gia la stessa responsabilita: solo gate advisory a diff bounded confrontato con PR scope, niente agente ulteriore o trigger duplicati. Controllare licenza di ogni skill e le sue dipendenze.

**Non dichiarare codice pronto o piattaforma supportata senza sorgente e test.**

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): AppLab: 80% → 90%.
- Motivazione: AppLab possiede già scope classifier e spec adapter, con test contract; nuova capability solo advisory confronto scope dichiarato/diff e dipendenze esplicite. Non duplicare motore centrale né review.
- Evidenze: https://github.com/riccardopinato/AppLab/blob/422f70976c2003467feabbef8797ec5e44014e12/scripts/ci_scope_v60g.py · https://github.com/riccardopinato/AppLab/blob/422f70976c2003467feabbef8797ec5e44014e12/tests/contracts/ci_scope_v60g_test.py · https://github.com/riccardopinato/AppLab/blob/422f70976c2003467feabbef8797ec5e44014e12/scripts/spec_lite_evidence_adapter.py · https://github.com/riccardopinato/AppLab/blob/422f70976c2003467feabbef8797ec5e44014e12/tests/contracts/spec_lite_evidence_adapter_test.py · https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/blob/d60c2e37b051bbb0846f0e438d937ff99a850de1/12-CAPABILITY-E-IMPLEMENTAZIONI/REGISTRO_CAPABILITY/CAP-0090.md
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
