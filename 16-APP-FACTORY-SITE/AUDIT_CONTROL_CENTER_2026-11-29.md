# App Factory Control Center — audit trasversale e leggibilità

**Data di verifica:** 29 novembre 2026  
**Factory baseline:** [App-Factory-Core `faefbd1d`](https://github.com/riccardopinato/App-Factory-Core/commit/faefbd1df4408835d687340f24cce49dedb252a8), Master v27, Golden Index v31  
**Autorità:** i registri canonici nei repository GitHub e le Product Bible delle app. La dashboard resta una proiezione derivata pubblica, non una fonte che promuove autonomamente gli stati.  
**Risultato:** riconciliazione fonte di tutte le 10 sezioni, con **audit funzionale profondo incompleto** per i singoli prodotti e per la Context Fleet. Stato del report: `PARTIAL`.

## Esiti per scheda

| Scheda | Evidenza verificata, aggiornamento | Rischio residuale |
| --- | --- | --- |
| Panoramica | Date separate di HEAD (29/11), CAP (fonte 08/11), Golden Registry (27/11) e Inbox idee (26/11); health table con stati reali | Snapshot non diventa dato live premendo F5 |
| Progetti | 29 voci pubbliche, +9 repository precedentemente omessi; 16 README di app/infrastruttura ispezionati; link/HEAD osservati | Non sono state collaudate fisicamente 29 app né promosse a RELEASE |
| Repository GitHub | 37 repo pubblici, SHA e link Actions; eliminata dipendenza dalla vecchia sottolista da 20 | La schermata mostra ultimo SHA osservato, non CI/feature PASS |
| Capability | Registro canonico 199 CAP / 441 associazioni; confronto ID + app + stato **0 differenze** | I singoli record canonici sono datati 08/11: non sono nuove prove fisiche |
| Donor & Golden | Golden Registry v31 aggiornato il 27/11, **63 record**. Aggiunti REA CLI (CERTIFIED PROCESS) e Product-Owned Design System (DRAFT). 20 Reuse Passport invariati | Certificazioni E3 donor e componenti E5 restano limitate al proprio perimetro |
| Idee e backlog | 32 voci visibili: 7 precedenti, 25 recuperate; 8 AUDMAIL candidate, 3 utility, 10 MAIL rinviate, ART/GAME/DOCK/TPL | Non rappresentano approvazioni automatiche o scelte di monetizzazione |
| Roadmap | Coda App Factory 10x canonica integrata in lettura: **57 task**, 35 VERIFIED per perimetro documentale/source, 21 PLANNED, 1 BLOCKED. I cinque maxi-step locali restano distinti e modificabili | Roadmap delle singole app non riconciliate singolarmente |
| Dipendenze e blocchi | Gate canonico `X10-008` visibile: revisione privata/provenienza/permessi prima dell'acquisizione codice | Il controllo dei blocker specifici di ogni app non equivale a chiusura |
| Riuso trasversale | 20 registrazioni donor/passport conservate, fonte pinned ri-letta; nessuna promozione oltre source scope | Gate consumer indipendenti e compatibilità fisica non provati |
| Context Fleet | Dataset 35 slot (32 pubblici, 3 privati anonimi) preservato; stato correttamente **HISTORICAL** | Ultima osservazione sistematica 11/11; cron/schedule e 35 workflow non ricollaudati |

## Sorgenti e SHA

- [REGISTRO_CAPABILITY.json](https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/blob/main/12-CAPABILITY-E-IMPLEMENTAZIONI/REGISTRO_CAPABILITY.json) — blob `53054c9246e163f41d0d8b9d2f4dc015dea8b01b` (fonte aggiornata 08/11)
- [GOLDEN_REGISTRY.yaml](https://github.com/riccardopinato/App-Factory-Core/blob/main/golden/GOLDEN_REGISTRY.yaml) — blob `079147d492b07b575a69113792077776af81a160` (fonte aggiornata 27/11)
- [PASSPORTS.json](https://github.com/riccardopinato/App-Factory-Core/blob/main/reuse/PASSPORTS.json) — blob `7b1b429cb2e503ae164466d1e25386d38cf1becc`
- [INBOX_IDEE.md](https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/blob/main/11-NUOVE-IDEE/INBOX_IDEE.md) — blob `fe7373de7988375a4b89f7b6dd784cc7120875e7` (nuove idee 26/11)
- [PROGRAM_QUEUE.json](https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/blob/main/19-APP-FACTORY-10X/PROGRAM_QUEUE.json) — blob `7e991a0fae2e47160c9a967087ac3c7567e78ff4`
- [Deploy Hub](data/deploy_hub.json) — 37 repo pubblici, 14 URL Web e 10 link APK/Actions, con evidence classificata per asset
- [Context Fleet](data/context_fleet.json) — blob storico `510700b42f10ef0fb527cce4fcb5ada447144aed`

## Accessibilità

Selettore caratteri in barra superiore e Impostazioni: 100%, **115% predefinito**, 130%, 145%. Le proprietà `font-size` CSS scalano con `--type-scale` senza zoom forzato; preferenza memorizzata nel `localStorage` esistente `appfactory-control-center-v1`. Nessun reset o sostituzione delle decisioni locali.

## Vincoli e follow-up

1. **Non confondere audit delle fonti con audit runtime delle app.** I 29 progetti sono collegati ai repository, ma restano necessari i test prodotto, i gate per Store/firmware, CI exact-head e le verifiche di firma APK.
2. **Context Fleet** necessita di un nuovo audit su 35 workflow/schedule con ricevute reali. I 3 slot privati non devono essere divulgati.
3. **Vercel** deve pubblicare la UI modificata con `target=production` nel progetto preesistente; una PR/merge GitHub e i JSON aggiornati da soli non verificano il sito live.
4. **Compatibilità localStorage**: progetti, idee, roadmap e capability modificati manualmente prevalgono sulla snapshot. Non rimuovere o resettare i record locali.
5. Il refresh giornaliero automatico può verificare i delta di GitHub/Deploy Hub; un audit settimanale che dichiari `COMPLETE` richiede evidenze per tutte le sezioni, non solo il timestamp.

**Gate richiesti:** test unit/schema/privacy e JavaScript syntax, exact-head CI, PR review/merge, deploy di produzione, controllo link finale.
