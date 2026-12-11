# A5 — Riconciliazione conservativa dei nuclei verificati e coda di prove

**Data:** 11 dicembre 2026. **Baseline Factory:** `0e05783c15be1537b01661ffe9474075190777fc` (CURRENT Master v27, Golden Index v32). **Fonti:** [A4](A4_CAPABILITY_SOURCE_AUDIT_2026-12-10.md), [A4.2](A42_CAPABILITY_PROPOSAL_RECONCILIATION_2026-12-11.md), [A4.3](A43_RECONCILIATION_132_2026-12-11.md) e rispettivi ledger immutabili.

## Decisione A5 sul registro canonico

- **207/207** associazioni storiche di Anna/Omni/Notes sono state sottoposte allo screening A4+A4.2+A4.3. **Non** significa 207 feature complete.
- Gli **8 nuclei scoped** e i **24 parziali** di A4.2, i **32 scoped** e i **10 parziali** di A4.3 e gli scope A4 **restano associati alle proprie evidenze**; un nucleo verificato non promuove automaticamente la CAP sovraordinata. Non duplicare motori già esistenti.
- I **76 esiti non equivalenti delle wave A4.2 e A4.3** (19 + 57; gli scope A4 sono valutati separatamente) non diventano implementazioni per somiglianza di nome. I 33 sotto rimangono senza prova diretta; no deduzione di assenza.
- **Decisione conservativa:** nessuna mutazione automatica di `implementation_status`, `product_decision` o `app_scope_completion` sui record delle CAP. Una promozione richiede collegamento preciso tra requisito, codice, test, source SHA, CI e percorso di produzione. Questo dossier è un overlay di riconciliazione **dentro il repository canonico**, non un registro concorrente.
- I limiti di dispositivi reali, provider, permessi, privacy, immagini/diritti, firma, Play e Store rimangono distinti dalla CI. Nessuna certificazione E4/E5 implicita.

## 33 casi senza prova diretta — coda completa

Derivati **esattamente** dai record `NO_DIRECT_EVIDENCE` nei ledger A4.3: **3 Anna, 30 Notes**. Non sono 33 nuove feature da implementare. Prima ispezionare UI/route/feature flag, codice nativo/provider, PR aperte e test mirati sullo stesso SHA; registrare outcome e delta, senza interpretare una mancata ricerca come assenza.

### Anna's Diary — 3 casi

| CAP | Scope richiesto | Stato canonico | Prova mancante / prossimo controllo |
|---|---|---|---|
| CAP-0062 | Best Conditions Engine sensori | PROPOSTA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0114 | Redazione PII e privacy copy di note e PDF | PROPOSTA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0197 | Marcatura attività tramite NFC volontario | PROPOSTA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |

### Notes-Ecosistema — 30 casi

| CAP | Scope richiesto | Stato canonico | Prova mancante / prossimo controllo |
|---|---|---|---|
| CAP-0004 | Overlay calendari esterni read-only | ROADMAP_STORICA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0005 | Esportazione esplicita eventi verso calendario | ROADMAP_STORICA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0030 | Professional Wallet CV attestati QR vCard | ROADMAP_STORICA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0066 | Trasferimento LAN QR HTTPS fidato | PROPOSTA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0080 | Document expiry and asset passport | PROPOSTA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0085 | Diarizzazione vocale locale per appunti riunioni | PROPOSTA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0086 | Sintesi vocale locale di note e contenuti editoriali | PROPOSTA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0121 | Lettura semplificata con originale affiancato | PROPOSTA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0122 | Estrazione di tabelle strutturate da immagini e PDF | PROPOSTA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0123 | Lettura bilingue sincronizzata di note e PDF | PROPOSTA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0125 | Ricostruzione valori numerici da grafici fotografati | PROPOSTA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0126 | Glossario personale contestuale e terminologia | PROPOSTA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0127 | Note video navigabili per capitoli e timestamp | PROPOSTA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0128 | Estrazione campi da form in schede canoniche | PROPOSTA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0131 | Riconoscimento formule a mano e conversione LaTeX | PROPOSTA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0132 | Diario sonoro e classificazione eventi acustici | PROPOSTA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0136 | Scontorno foto in elementi canvas riutilizzabili | PROPOSTA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0137 | Oggetti 3D da fotografie collegati alle note | PROPOSTA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0138 | Ink sincronizzato al tempo di una registrazione | PROPOSTA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0139 | Studio del movimento da video con pose annotate | PROPOSTA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0140 | Analisi forense non conclusiva delle immagini | PROPOSTA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0154 | Routine predittive con Markov solo opt-in | PROPOSTA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0164 | Query e scripting locale su note e knowledge base | PROPOSTA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0183 | Punti, ricompense e progressione volontaria delle task | PROPOSTA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0186 | Trasporto decentralizzato P2P per dati condivisi cifrati | PROPOSTA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0187 | Editing Typst/matematica con anteprima verificabile | PROPOSTA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0191 | Editor multipannello con due note e split sincronizzato | PROPOSTA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0197 | Marcatura attività tramite NFC volontario | PROPOSTA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0198 | Cattura audio di sistema e trascrizione locale consensuale | PROPOSTA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |
| CAP-0199 | Interfaccia MCP/API locale per lettura controllata di agenda e task | PROPOSTA | Flusso UI, adapter/provider, feature flag, PR e test dedicato; NO_DIRECT_EVIDENCE. |

## Estensione A5 — Art Drift e GalleryDrift

Entrambe erano già presenti in A4 con scope fonte/test su SHA immutabili. **Non hanno ancora associazioni CAP/app canoniche**: il crosswalk seguente è consultivo e non crea CAP né ammette automaticamente nuovi consumer.

| Repository | Contratto | Evidenza A4 | Nucleo attestato | Limite non attestato |
|---|---|---|---|---|
| Art Drift | CAP-0042 | PARTIAL_CI | Cataloghi museali + thumbnail offline in parte + pacchetti editoriali source-bound per 6 lingue in Art Drift. | Nuova associazione CAP non deliberata; diritti artwork/pack e nuove wave PR restano gate; non tutto il catalogo è disponibile offline. |
| Art Drift | null | SCOPED_CI | Canvas infinito source-agnostic e Drift Core canonico con world deterministico, culling, zoom/pan e test. | Non clonare core in Gallery; upgrade pin e QA visiva/device sono separati. |
| Art Drift | null | SCOPED_CI | Doppelgänger già integrato come quiz/curiosità con coppie immagini incorporate offline e test UI. | Revisione qualità delle coppie, diritti e collaudo estetico; non riscrivere il gioco. |
| Art Drift | null | PARTIAL_CI | Ricerca musei da Met/Cleveland con filtri diritti e allowlist dei media. | Acquisizione per nuovi musei e diritti delle immagini restano separati dal codice della ricerca. |
| Art Drift | null | UNMERGED_PR | Pilota 100 opere / sei lingue nel ramo PR Art Drift #136, non attestato in main. | Non contare cataloghi o testi di questa PR come integrati finché non è mergiata e verificata. |
| GalleryDrift | null | SCOPED_CI | GalleryDrift usa `drift_core` via git SHA esplicito e possiede un canvas locale per foto autorizzate. | Il pin 564396... è precedente ad ArtDrift main; nessuna prova E5 sulla versione Core più recente. |
| GalleryDrift | null | SCOPED_CI | AlbumPager bounded lazy con prefetched next page, gestione errore e ordine preservato >800 elementi. | Pura logica Dart testata; prestazioni/permessi su dispositivo fisico separati. |
| GalleryDrift | null | SCOPED_CI | Cartelle selezionate esplicitamente, preferiti e lingua salvati in preferenze locali. | Privacy/permessi reali su diversi telefoni non coperti dal test fake prefs. |
| GalleryDrift | null | PARTIAL_CI | Ricerca unificata tra nome foto, cartella e label ML Kit facoltative. | Non riconoscimento universale di persone/luoghi, non garantita copertura ML Kit su tutti i device. |
| GalleryDrift | null | UNMERGED_PR | Cestino Android evoluto e riconoscimento automatico del ramo Gallery #12, non merger sul main. | Non presentare gli affinamenti PR #12 come presenti nella versione corrente. |

**Art Drift** source `dac4e9267dcecb5ebc0d7c22605f42030536c709`, [CI](https://github.com/riccardopinato/ArtDrift-Infinite-Art-Gallery/actions/runs/48313495499). **GalleryDrift** source `f8b19a5669c3149a60ffd0de04ec7c54aa588c60`, [CI](https://github.com/riccardopinato/GalleryDrift/actions/runs/48514621838). Il pin Drift Core di GalleryDrift richiede una verifica di compatibilità con il main più recente di Art Drift, **non** un upgrade cieco. Le PR non mergiate non sono funzionalità main.

## Gate per chiudere A5

1. Per ciascuno dei **33**: prova diretta sullo stesso SHA o esito esplicito `NOT_VERIFIED`, con motivo e link; distinguere implementato parziale, affine, assente provato e non esaminabile. La coda non va chiusa solo perché compare il nome in un file.
2. Per Art/Gallery: verificare contratto produttore/consumer Drift Core, cache/decode e regression Android sui rispettivi SHA; provare UX su dispositivo e diritti delle immagini separatamente. Nessuna importazione automatica nel catalogo CAP senza decisione di associazione.
3. Solo dopo gli esiti puntuali, aggiornare i campi canonici delle singole CAP che soddisfano i gate e rigenerare le viste del catalogo tramite script esistenti con CI green. Non applicare un batch di promozioni immotivate.

## A5.1 — Riesame puntuale delle 33 code di evidenza (11/12/2026)

[**Ledger A5.1 per tutte le 33 coppie app/CAP**](A51_DIRECT_PROOF_REVIEW_2026-12-11.json) · [Test di invarianza](../../tests/capability_a51_test.py) · [CI capability catalog PASS, run 48761730754](https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/actions/runs/48761730754).

Sono state effettuate ricerche mirate del codice sul default branch per 33 contratti, ispezionati direttamente alcuni sorgenti confinanti (QuickCaptureBridge, PdfWorkspaceScreen e CalendarLocaleConfig in Notes), eseguite ricerche PR per i rispettivi temi e riconciliati i risultati con gli SHA del precedente audit A4.3. **La ricerca per keyword non equivale a revisione esaustiva di ogni route/widget/test/PR** e non riproduce automaticamente il checkout immutabile; gli esiti rimangono conservativamente `NOT_VERIFIED_AFTER_TARGETED_SEARCH` finché manca prova diretta.

Il **registro sorgente** `REGISTRO_CAPABILITY.json` ora contiene il campo per-app `a51_proof_review` sulle **32 CAP distinte** che rappresentano **33 abbinamenti** (CAP-0197 appartiene a due app). Ogni riferimento punta al ledger; **nessuno stato `app_states`, `app_scope_completion` o `product_decision` è promosso**. Le schede Markdown derivate restano generate automaticamente da `build_catalog.py`; nessuna loro modifica manuale.

La CI di catalogo prova che struttura JSON, 199 CAP, 441 associazioni, viste generate e test A4/A4.2/A4.3/A5.1 rimangono coerenti. **Non prova** l'esistenza o assenza delle 33 feature, né il wiring UI di produzione, il device o una distribuzione. La PR deve restare Draft finché non vengono raccolte le evidenze specifiche richieste dal singolo caso e non si verifica il gate exact-head finale.

## A5.2 — Gate di prova per ciascuna delle 33 associazioni (11/12/2026)

- **[Ledger machine-readable A5.2 — 33/33](A52_FEATURE_PROOF_GATES_2026-12-11.json)** con query di ricerca, sorgente adiacente ispezionata a SHA immutabile dove pertinente, entrypoint UI ancora da dimostrare, test specifico necessario e PR candidate esaminate per filename.
- **12 ancore di codice adiacente**, con esito esplicitamente *non equivalente alla capability*; **7 candidate PR** con file-list controllata, senza promozioni sulla base di match lessicali.
- **[Test anti-promozione e copertura](../../tests/capability_a52_test.py)**, aggiunto alla pipeline `capability-catalog.yml`.
- Nel `REGISTRO_CAPABILITY.json` il campo per app `a52_proof_gate` collega le **32 CAP distinte / 33 coppie app-CAP**. Gli stati esistenti, i gate prodotto, la CI device e le release **non sono stati modificati**.

**Evidenza concreta e confini**: `Notes-Ecosistema/flutter_app/lib/src/domain/calendar_locale.dart` fornisce una griglia di date locale, non dimostra l'overlay del Calendar Provider; `smart_capture_sheet.dart` usa OCR latino, non è un riconoscitore di formule manoscritte; `PdfToolboxBridge` implementa estrazione di pagine, merge, rotate e reorder (in preview/QA), non estrae tabelle strutturate; `quick_capture_bridge.dart` usa un MethodChannel per capture ingresso, non prova audio di sistema tramite MediaProjection. Le liste file delle PR #5 e #7 di Notes e delle PR #154, #283, #245 di Anna mostrano ambiti confinanti; non costituiscono una review di ogni diff e non giustificano promozioni.

**Limite operativo**: l'esame documenta 33 contratti e un insieme selezionato di sorgenti/PR pertinenti; **non è ancora una scansione esaustiva di ogni route, test o diff sul checkout delle due app, né un collaudo Android**. Il gate funzionale A5.2 rimane quindi aperto per tutti e 33; distinguere il **PASS del catalogo** dalla **certificazione della feature**.

## A5.3 — Decisione fonte per tutte le 33 coppie (11/12/2026)

[**Ledger A5.3 completo**](A53_DIRECT_SOURCE_DECISIONS_2026-12-11.json) · [Test A5.3](../../tests/capability_a53_test.py).

- Inventariati per intero gli alberi Git *pinned*: **Notes 370 file**, **Anna 652 file**, entrambi `truncated=false`. L'inventario non implica che ogni file sia stato letto.
- Ispezionati direttamente sorgenti nativi/Flutter, UI e test pertinenti: calendario locale, audio capture, OCR, PDF toolbox, editor, whiteboard/ink, knowledge, sync e privacy; in Anna moduli privacy, rituali, organizzazione e relativi test. Registrata, in ogni riga, la miglior evidenza adiacente con URL sul commit immutabile.
- Eseguite **33 ricerche PR per ID CAP** nei repository sorgenti: **nessun match dichiarato come CAP specifica**. Verifiche PR per temi e filename candidate già nel ledger A5.2; l'assenza del nome CAP nel titolo non prova l'assenza di una modifica equivalente.
- Risultato **0/33 capability nuove dimostrate end-to-end**. Per ognuna mancano almeno una o più tra: codice del contratto completo, route UI abilitata in produzione, test specifico e sua esecuzione, diff PR attribuibile, QA dispositivo.
- Il catalogo canonico `REGISTRO_CAPABILITY.json` collega tutte le **32 CAP distinte**, senza modificare alcuno stato storico, gate di prodotto o release.

Esempi dei confini verificati: `InkPoint` di Notes conserva coordinate e pressione senza un tempo condiviso con registrazioni; `AudioRecorder` salva m4a da microfono e non dimostra MediaProjection; l'OCR ha `TextRecognitionScript.latin`, non il riconoscimento matematico; il PDF toolbox è un trasformator di pagine in QA, non un estrattore tabellare; il file di privacy copy Notes esclude esplicitamente l'uso come PDF redaction e non dimostra CAP-0114 di Anna. Le feature adiacenti **non vanno attribuite** alla CAP senza ulteriori integrazioni.

**Decisione di readiness**: il materiale A5/A5.1/A5.2/A5.3 può essere sottoposto a review/merge **come audit conservativo**, dopo CI esatta e code review; il merge non certifica l'implementazione o assenza delle 33 feature. Se l'obiettivo è invece promuovere gli stati, occorrono interventi e test puntuali nei repository applicativi.
