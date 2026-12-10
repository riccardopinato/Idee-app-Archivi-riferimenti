# Capability A2 — riconciliazione verificabile su tre assi
Data: 10 dicembre 2026  
Factory: `24971bfc4913d4d9be399c138185fb089e30c970`

## Cosa è stato implementato

Lo script deterministico [`scripts/reconcile_capability_evidence.py`](../../scripts/reconcile_capability_evidence.py) percorre le **199 CAP e tutte le 441 associazioni app–CAP** del registro canonico, senza modificarle. Produce un JSON derivato, opzionale, per la verifica da CI:

```bash
python3 scripts/reconcile_capability_evidence.py --json /tmp/capability-a2.json
python3 -m unittest discover -s tests -p 'capability_reconciliation_test.py' -v
python3 scripts/build_catalog.py --check
```

Per ogni associazione separa:

| Asse | Sorgente | Regola |
| --- | --- | --- |
| Evidence tecnico | `app_states`, `implementation_evidence`, `anna_full_source_audit` | Stato storico conservato; CI su un vecchio SHA non equivale a CI sul HEAD osservato |
| Decisione prodotto | `app_product_decisions` | Le 56 voci `DA_VALUTARE` della ricerca OSS95 restano **da valutare**, non sono delibere di approvazione; stati forti richiedono `evidence_ref` |
| Completamento reale | `app_scope_completion` eventuale, `partial_source_evidence_v28` | Il flag storico `full_capability_complete:false` giustifica **PARZIALE**; in assenza di prova di ambito, **DA_VERIFICARE**, non COMPLETA |

Il report segnala HEAD superati o non accessibili, risultati CI senza strutturazione puntuale, nomi legacy di app non riconciliati con repository, decisioni mancanti e delta funzionali, senza fabbricare PASS.

## Casi ad alta priorità esaminati

- **CAP-0102 — Anna's Diary:** il registro storico indica `CI_VERIFIED` per il nucleo di suggerimenti basati su slot liberi. La prova `partial_source_evidence_v28` dice espressamente *assisted rescheduling source, not an alternative-plan optimizer*, `full_capability_complete=false`. Pertanto l'audit A2 produce `PARZIALE` senza revocare il test storico. Manca confronto completo dei piani alternativi.
- **CAP-0014 — Anna's Diary:** `CI_VERIFIED` storico, file `lib/src/event_memory_capture.dart`, test `test/v107_a1_event_to_memory_test.dart`. Manca il record `implementation_evidence` strutturato (pur essendo presente `anna_full_source_audit`). Il report lo segnala per integrazione evidence-safe, non lo promuove automaticamente.
- **CAP-0042 — Art Drift:** catalogo museale/multilingua presente nei sorgenti, ma non ancora associato a questa CAP storica. La decisione sull'associazione richiede crosswalk sul preciso contratto offline/editoriale, non clone della CAP o asserzione Store.
- **CAP-0147 — Omni Cleaner:** la Home Color Bento non dimostra da sola la personalizzazione riordinabile e persistente richiesta dall'ID; nessuna nuova associazione viene inserita senza test.

## Output e limiti

Il JSON A2 è un **report derivato**, non un nuovo database canonico e non sostituisce le viste `PER_APP`, il Product Bible o i gate dei singoli prodotti. La fase A3 consisterà nel riversare soltanto le verifiche di sorgente/CI attuali nel `REGISTRO_CAPABILITY.json` e rigenerare le viste canoniche nello stesso PR. Nessuna nuova CAP o modifica a tutti i 441 stati viene inventata da un inventario di HEAD.
