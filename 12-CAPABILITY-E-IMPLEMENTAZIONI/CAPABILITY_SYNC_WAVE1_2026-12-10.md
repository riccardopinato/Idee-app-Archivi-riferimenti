# Capability Sync — ondata A1 (10 dicembre 2026)

**Stato: SOURCE INVENTORY HEAD VERIFIED; CAP APP-STATE RECONCILIATION PENDING.**  
Factory baseline: `riccardopinato/App-Factory-Core@24971bfc4913d4d9be399c138185fb089e30c970` (Master v27, Golden Index v32).  
Fonte dei 44 HEAD: API GitHub autenticata, branch di default di ogni repository il 10/12/2026. Non sono stati verificati con questo passaggio i consumer feature/test/CI su 44 repository.

## Delta di inventario

- Precedente: 31 repository indicizzati e verificati all'08/11/2026.
- Nuovo: 44 repository **accessibili** e con SHA HEAD verificato; **15 nuove voci**, 29 HEAD cambiati rispetto allo storico, 2 voci storiche non presenti nell'elenco attuale. Totale archivio **46 voci** preservando lo storico.
- Le due voci storiche `app-fotografia` e `In-Cucina-con-gli-Anime` sono mantenute con HEAD storico e `access_status=NOT_IN_ACCESSIBLE_OWNER_LIST_2026-12-10`. Non dedurre cancellazione o rinomina, né trasferire automaticamente package, CAP o evidenze.
- Per i 29 HEAD cambiati, `source_diff_status=NOT_REVIEWED_AT_NEW_HEAD`: nessun test o implementazione attribuito al nuovo commit. L'autoreferenza di questo archivio è pre-PR e non costituisce un consumer.

## Stato canonico preservato

Il registro `REGISTRO_CAPABILITY.json` rimane **199 CAP / 441 associazioni / 48 app o idee**, con 10 `CI_VERIFIED`, 2 `SOURCE_CONFIRMED`, 98 `SOURCE_REPORTED`, 2 `DONOR_REPORTED`, 15 `ROADMAP_STORICA` e 314 `PROPOSTA`. Non aggiungere ID né promuovere le prove sulla base del solo censimento HEAD.

### Già documentate come CI_VERIFIED (Anna's Diary, scope limitato)

`CAP-0001`, `CAP-0002`, `CAP-0003`, `CAP-0005`, `CAP-0014`, `CAP-0069`, `CAP-0077`, `CAP-0102`, `CAP-0111`, `CAP-0113`. Sono stati verificati come **stati già presenti nel catalogo**, non ricertificati sul HEAD del 10/12/2026. Per `CAP-0014` e `CAP-0102` non risulta un campo `implementation_evidence` strutturato nell'attuale JSON: audit mirato prima di dichiarare `COMPLETA_PER_SCOPE`. Anche le altre CAP richiedono un confronto delta sul codice e percorso UI attuali.

### Crosswalk per deduplicazione (nessuna nuova CAP assegnata)

| Responsabilità proposta | Esistente da confrontare | Prove mancanti prima dell'ammissione |
| --- | --- | --- |
| Store Readiness evidence orchestration | Store Release Readiness Golden CANDIDATE + AppLab P2 | Contratto non duplicato, snapshot source e consumer test |
| TinyAI On-Device Model Admission | AI Models TAI-001…052 + Golden Single Donor | Licenze, delta ARM64, runtime reale E4, consumer |
| Infinite Media Canvas Virtualization | CAP canvas/ink + ENG-0006, Art Drift, GalleryDrift | Contratto rendering/media distinto dall'ink, sorgenti e test |
| Editorial Semantic QA / incremental provenance | Core Semantic QA 1.0.1 e Fast Track 4.3 | Non duplicare motore; delimitare adapter e contenuti pubblici |
| Media Rights / Source Passport | Golden Provenance, Offline Packs, catalogo Art Drift | Test sull'identità asset e diritti, evitare certificazione da URL |

## Passaggi A2–A3

1. Diff dei 29 source HEAD cambiati, con priorità alle app associate al catalogo e alle 15 nuove entrate; le infrastrutture rimangono non consumer.
2. Verifica puntuale `CAP-0042` per Art Drift e l'eventuale consumer GalleryDrift. Se proposta come associazione, aggiornare solo il record canonico e rigenerare tutte le viste.
3. Separare per app `app_states`, `app_product_decisions` (solo decisioni del proprietario provate) e completamento `COMPLETA_PER_SCOPE/PARZIALE/DA_VERIFICARE`, senza inferenze da README.
4. Ogni modifica `REGISTRO_CAPABILITY.json` richiede `python3 scripts/build_catalog.py`, `python3 scripts/build_catalog.py --check`, CI exact-head e gate di PR. Se gli strumenti di rigenerazione non sono disponibili, **non** dichiarare una sincronizzazione finale.

**Non cambia:** Product Bible, roadmap app, Golden, Core, donor registry, AppLab, Store o release. Questa ondata è un primo aggiornamento operativo dell'inventario, non il completamento globale delle capability.
