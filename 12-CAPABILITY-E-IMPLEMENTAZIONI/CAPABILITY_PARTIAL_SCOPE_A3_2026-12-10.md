# Capability A3 — dodici contratti implementati solo parzialmente

**Data di ammissione:** 10/12/2026 · **Factory:** `24971bfc4913d4d9be399c138185fb089e30c970`

## Cambio effettivo del registro canonico

Nel solo `REGISTRO_CAPABILITY.json` sono stati aggiunti **12** oggetti `app_scope_completion`, ciascuno nel record CAP e nell'app corretti. Lo stato di completamento è **`PARZIALE`** per il perimetro documentato dalla precedente `partial_source_evidence_v28`. Non sono nuove CAP, non modificano le 441 associazioni o le decisioni prodotto, e non revocano i livelli di evidenza storici.

| CAP | App | Nucleo esistente / funzione ancora non coperta |
| --- | --- | --- |
| CAP-0032 | Notes-Ecosistema | [local deterministic search, not external multilingual embeddings](https://github.com/riccardopinato/Notes-Ecosistema/blob/cd3e28f3a22bbd9cd25bf8c6b76b44dc66bdb4f7/flutter_app/lib/src/domain/semantic_embeddings.dart) |
| CAP-0032 | Wonderlog | [independent hybrid search consumer without persisted ANN](https://github.com/riccardopinato/Wonderlog/blob/b4840e845336fb6df6f823986b8cf0a731e66a35/flutter/lib/features/search/domain/hybrid_search.dart) |
| CAP-0042 | World-Days | [sourced six-locale stories; no Store claim](https://github.com/riccardopinato/World-Days/blob/bb662cb21506b6157658f43070c2059c960637b5/lib/domain/observance_detail_facts.dart) |
| CAP-0093 | Notes-Ecosistema | [selected checklist items become one canonical task](https://github.com/riccardopinato/Notes-Ecosistema/blob/cd3e28f3a22bbd9cd25bf8c6b76b44dc66bdb4f7/flutter_app/lib/src/domain/note_to_checklist.dart) |
| CAP-0096 | Notes-Ecosistema | [read-only dependency cycle checks, no recurrence](https://github.com/riccardopinato/Notes-Ecosistema/blob/cd3e28f3a22bbd9cd25bf8c6b76b44dc66bdb4f7/flutter_app/lib/src/domain/project_dependency_review.dart) |
| CAP-0098 | Notes-Ecosistema | [derived knowledge graph, not complete mindmap](https://github.com/riccardopinato/Notes-Ecosistema/blob/cd3e28f3a22bbd9cd25bf8c6b76b44dc66bdb4f7/flutter_app/lib/src/domain/knowledge_graph.dart) |
| CAP-0102 | Agenda-per-Anna | [assisted rescheduling source, not an alternative-plan optimizer](https://github.com/riccardopinato/Agenda-per-Anna/blob/ab5360b78187a643e2b101be21e6951441406059/lib/src/quick_wins2.dart) |
| CAP-0103 | Notes-Ecosistema | [read-only dependency diagnostics](https://github.com/riccardopinato/Notes-Ecosistema/blob/cd3e28f3a22bbd9cd25bf8c6b76b44dc66bdb4f7/flutter_app/lib/src/domain/project_dependency_review.dart) |
| CAP-0106 | Notes-Ecosistema | [workload budget, no full meeting heatmap](https://github.com/riccardopinato/Notes-Ecosistema/blob/cd3e28f3a22bbd9cd25bf8c6b76b44dc66bdb4f7/flutter_app/lib/src/domain/project_workload_guard.dart) |
| CAP-0112 | Notes-Ecosistema | [authored Q/A, no certified PDF OCR/SRS](https://github.com/riccardopinato/Notes-Ecosistema/blob/cd3e28f3a22bbd9cd25bf8c6b76b44dc66bdb4f7/flutter_app/lib/src/domain/guided_study.dart) |
| CAP-0142 | Agenda-per-Anna | [personal future letters, not shared capsules](https://github.com/riccardopinato/Agenda-per-Anna/blob/ab5360b78187a643e2b101be21e6951441406059/lib/src/diary/diary_memories.dart) |
| CAP-0144 | Agenda-per-Anna | [privacy-masked launcher bridge; hardware not validated](https://github.com/riccardopinato/Agenda-per-Anna/blob/ab5360b78187a643e2b101be21e6951441406059/lib/src/home_widget_bridge.dart) |

## Gate espliciti

- `state=PARZIALE` non equivale a una funzione `COMPLETA_PER_SCOPE`; `contract_completion_confirmed=false`.
- `evidence_source_sha` è il commit **storico** citato nella prova sorgente, non il corrente HEAD del 10 dicembre.
- `current_head_device_pass=false` segnala che il campo non dispone di prova fisica corrente; non è una conclusione che il dispositivo abbia fallito.
- `remaining_gate` conserva la richiesta tecnica specifica della CAP originale.
- Prodotti con `SOURCE_REPORTED` non vengono promossi a `CI_VERIFIED` solo per la presenza di codice; `CAP-0102` conserva la CI circoscritta al nucleo di ripianificazione, ma non all'ottimizzatore di piani alternativi.

## Validazione

`python3 scripts/build_catalog.py --check` deve essere verde; `python3 scripts/reconcile_capability_evidence.py` deve verificare tutte le CAP/app e i dodici `PARZIALE` con i riferimenti. Questo intervento **non** inserisce risultati inesistenti in `GIA_INTEGRATI.md`: la prova puntuale di chiusura dell'intera funzione e del consumer è ancora da raccogliere.

Confronto della fase precedente: [A2 — analisi a tre assi](CAPABILITY_RECONCILIATION_A2_2026-12-10.md).
