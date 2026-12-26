# Catalogo centrale capability — App Factory

## 26/12/2026 — Riconciliazione scope consegnati

[Registro unico](REGISTRO_CAPABILITY.json): evidenze scope parziali exact post-main per Wonderlog #46, Omni #106, TrailPath #54 e FocuSense #14. Tre associazioni SOURCE_REPORTED passano a verifica stato, Omni conserva lo stato storico A4 con gate delta esplicito; non duplicare i nuclei già implementati. Nessun CAP completo, device, rilascio o punteggio promosso.

## 26/12/2026 — Fattibilità e utilità riequilibrate

[Audit e delta](AUDIT_PRIORITA_PORTAFOGLIO_2026-12-26.md) · [Ledger di 199 CAP](AUDIT_PRIORITA_PORTAFOGLIO_2026-12-26.json) · [Classifica aggiornata](CLASSIFICA_PRIORITA.md). Tutte le 441 associazioni sono state riesaminate; le prove parziali restano distinte da integrazione e collaudo. Nessuna nuova approvazione di prodotto.

## 12/12/2026 — Wave A6.4: GalleryDrift privacy opt-in (solo ramo Draft)

[**Audit default-off e collaudo privacy su Android**](A64_GALLERY_OPTIN_PRIVACY_2026-12-12.md) · [Matrice fisica 48 casi aggiornata](A63_ART_GALLERY_PHYSICAL_QA_MATRIX_2026-12-12.json). Nella PR Gallery [#12](https://github.com/riccardopinato/GalleryDrift/pull/12) il default implicito ON è sostituito da **OFF fino a consenso esplicito** (6 lingue), job preesistenti cancellati se non autorizzati, analisi manuale in primo piano e cancellazione effettiva delle etichette locali. **CI exact-head della PR Gallery #12 PASS** ([run Android 48975435408](https://github.com/riccardopinato/GalleryDrift/actions/runs/48975435408), APK ARM64 interno, firma di test); **test device 48 NOT_RUN, Play e release non approvati.**

## 12/12/2026 — Wave A6.3: APK CI finali e 48 prove fisiche ancora aperte

[**Runbook dispositivo e artifact esatti**](A63_ART_GALLERY_DEVICE_ACCEPTANCE_2026-12-12.md) · [Matrice completa 48 casi (32 Gallery, 16 Art)](A63_ART_GALLERY_PHYSICAL_QA_MATRIX_2026-12-12.json). Art [#136 Android/Web/editorial PASS](https://github.com/riccardopinato/ArtDrift-Infinite-Art-Gallery/actions/runs/48800586680); Gallery [#12 Android/ARM64 PASS](https://github.com/riccardopinato/GalleryDrift/actions/runs/48800789622). Tutte le **48 prove hardware sono NOT_RUN**, nessuna firma Store/collaudo device/diritto immagine promosso. Rami app Draft, PR archivio #206 audit-only.

## 11/12/2026 — Wave A6.2: PR Art #136 e Gallery #12 riconciliate senza merge

[**Ledger e dossier A6.2**](A6_ART_GALLERY_CROSS_AUDIT_2026-12-11.md#a62--due-pr-riallineate-ai-rispettivi-main-11122026): Art #136 ora 3 soli file source-only su main, Gallery #12 integra 27 file e conserva prefetch, decode memory bounds e pin Drift Core stabile. Entrambe Draft, 0 commit indietro. Le CI exact-head di Art/Gallery sul nuovo head sono riportate nel ledger `a62`; QA dispositivo/diritti e decisione privacy restano gate. Nessuna modifica 199 CAP/441 associazioni.

## 11/12/2026 — Wave A6: Art Drift ↔ GalleryDrift, Drift Core e PR separate

[**Audit incrociato A6 su tutti i 10 scope**](A6_ART_GALLERY_CROSS_AUDIT_2026-12-11.md) · [Ledger A6](A6_ART_GALLERY_CROSS_AUDIT_2026-12-11.json). Verificati main Art `55e847a9...` e Gallery `a55e315a...` con CI exact-head PASS; Core Git pin Gallery `564396...` rispetto all'ultimo Core `39104da...`: opt-in masonry, fallback legacy; [CI Android esatta del consumer sul pin aggiornato PASS](https://github.com/riccardopinato/GalleryDrift/actions/runs/48774957539), QA fisica ancora aperta. [PR Art #136](https://github.com/riccardopinato/ArtDrift-Infinite-Art-Gallery/pull/136) e [Gallery #12](https://github.com/riccardopinato/GalleryDrift/pull/12) restano Draft/non mergiate e indietro rispetto ai main; [Gallery #30](https://github.com/riccardopinato/GalleryDrift/pull/30) testa il solo pin Core senza merge. **199 CAP/441 associazioni invariati**, CAP-0042 solo crosswalk consultivo, nessuna nuova certificazione release/device.

## 11/12/2026 — Wave A5–A5.3: riconciliazione conservativa dei 33 casi

[**Dossier A5 e confini Art Drift/GalleryDrift**](A5_EVIDENCE_RECONCILIATION_2026-12-11.md) · [A5.1: screening 33 casi](A51_DIRECT_PROOF_REVIEW_2026-12-11.json) · [A5.2: gate codice/UI/test/PR](A52_FEATURE_PROOF_GATES_2026-12-11.json) · [A5.3: decisioni a SHA](A53_DIRECT_SOURCE_DECISIONS_2026-12-11.json). Inventariati gli alberi Git di Anna (652 file) e Notes (370 file), con lettura mirata di sorgenti e test. **33/33 coppie controllate**, **32 CAP distinte collegate nel JSON canonico**, **0 nuove certificazioni**: mancata prova non equivale ad assenza. Nessuno stato applicativo, gate di prodotto o release modificato. [PR #204](https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/pull/204).

## 11/12/2026 — Wave A4.3: tutte le 132 coppie residue schermate

[**Audit completo A4.3: 132 righe, codice, test e differenze reali**](A43_RECONCILIATION_132_2026-12-11.md) · [Anna: 61 evidenze](A43_ANNA_REMAINING_2026-12-11.json) · [Notes: 71 evidenze](A43_NOTES_REMAINING_2026-12-11.json). Ora sono **207/207** le associazioni Anna/Omni/Notes passate al filtro anti-duplicazione A4/A4.2/A4.3: 32 scoped code, 10 partial, 57 adjacent/non equivalent, 33 senza prova diretta nella wave. Nessuna promozione di capability o approvazione prodotto; `NO_DIRECT_EVIDENCE` non equivale a codice assente.

## 11/12/2026 — Wave A4.2: 51 `PROPOSTA` confrontate con il codice

[**Analisi A4.2, 51 casi e CI Flutter Notes su SHA**](A42_CAPABILITY_PROPOSAL_RECONCILIATION_2026-12-11.md) · [Ledger A4.2](A42_PROPOSAL_SOURCE_EVIDENCE_2026-12-11.json). Prima di proporre una feature, filtrare la coda `DA_VALUTARE` con A4+A4.2: 8 nuclei implementati per scope, 24 parziali, 19 solo affini e 132 associazioni ancora da approfondire. Nessun aggiornamento dello stato canonico. [PR A4.2](https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/pull/202).

## 10/12/2026 — Wave A4: prove sorgente effettive su cinque app

[**Audit per scope su Anna, Omni Cleaner, Art Drift, GalleryDrift, Notes**](A4_CAPABILITY_SOURCE_AUDIT_2026-12-10.md) · [Ledger JSON con prove e test](A4_SCOPED_SOURCE_EVIDENCE_2026-12-10.json). I 35 finding non implicano completamento delle 207 associazioni canoniche; nuovo controllo anti-duplicazione produce una coda conservativa senza modificare gli stati. [PR A4](https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/pull/201).

## 10/12/2026 — Wave A3: dodici record PARZIALE nel registro unico

[**Ammissione dei 12 completamenti parziali documentati**](CAPABILITY_PARTIAL_SCOPE_A3_2026-12-10.md): la dimensione `app_scope_completion` è ora presente nelle CAP interessate, con `evidence_source_sha` e perimetro. Stati implementativi, 199 CAP, 441 associazioni e 56 `DA_VALUTARE` precedenti rimangono invariati. [PR A3](https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/pull/200).

## 10/12/2026 — Wave A2: riconciliazione a tre assi e gate CI

[**Audit funzionale CAP/app e casi CAP-0102/0014**](CAPABILITY_RECONCILIATION_A2_2026-12-10.md). Nuovo generatore solo report deriva evidence tecnica, decisione prodotto e completamento reale dalle 199 CAP / 441 associazioni senza inventare promozioni. Il catalogo canonico rimane unico; [PR A2](https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/pull/199) include test CI sullo scope.

## 10/12/2026 — Wave A1: inventario GitHub 44 HEAD verificati (non certificazione CAP)

[**Riconciliazione A1 e gate A2/A3**](CAPABILITY_SYNC_WAVE1_2026-12-10.md): 44 repository accessibili con HEAD verificato, 15 nuovi nell'inventario e 29 HEAD cambiati rispetto alla fotografia dell'08/11; 2 vecchie voci conservate come non accessibili. `SOURCE_INVENTORY.json` contiene 46 voci storiche/correnti. **199 CAP, 441 associazioni e stati tecnici invariati**; HEAD non prova implementazione/CI/device. [PR #198](https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/pull/198).

## 27/11/2026 — Spec Kit: admission E1 e dedup trasversale (solo ricerca)

[**Audit di ammissione GitHub Spec Kit con matrice 20 componenti**](OSS_GITHUB_SPEC_KIT_ADMISSION_2026-11-27.md) · [JSON strutturato](OSS_GITHUB_SPEC_KIT_ADMISSION_2026-11-27.json). Release stabile v1.4.5 MIT, SHAs pin, decisioni REUSE/NEW/DUPLICATE vs Core/Golden/AppLab/Agent Core. **Nessun CAP-NNNN nuovo, nessuna Golden promossa e nessuna app modificata.**

## 26/11/2026 — Crosswalk di otto opportunità da audit email (research only)

[**Apri la matrice di deduplicazione e gli issue nei repository consumer**](AUDIT_EMAIL_8_CAP_CROSSWALK_20261126.md): 8 idee con ID `AUDMAIL-20261126-01…08`, inclusa una nuova app candidata e 7 migliorie/strumenti esistenti. Confronto preliminare con CAP-0011/0043/0070/0093 e altri record. **Nessun CAP-NNNN assegnato, nessuna modifica al registro JSON tecnico**, nessuna roadmap o certificazione alterata: per l'ammissione CAP servono revisione delta, kit, generazione viste e CI.

## 19/11/2026 — Reverse Engineering & Software Intelligence (REA)

**5 maxi-step REA:** [AppLab modalità Desktop/Android/Flutter + donor review (PR #238)](https://github.com/riccardopinato/AppLab/pull/238) · [intake E1 di questo catalogo](../scripts/rea_review_to_catalog.py) · [pilot indipendente Omni Cleaner (PR #44)](https://github.com/riccardopinato/Android-Omni-Cleaner/pull/44). Esiti reali: **PASS** su AppLab Desktop/.NET, Flutter Gallery, Omni Cleaner APK/JADX e Adaptive Landscape Flutter ARM64. [Golden Core Index v31: CERTIFIED PROCESS limitato](https://github.com/riccardopinato/App-Factory-Core/pull/122), non CERTIFIED GOLDEN; repo REA esterno rimane E1.


[Candidato E1 e dossier donor](REVERSE_INTELLIGENCE_REA_2026-11-19.md) · [metadati strutturati](REVERSE_INTELLIGENCE_REA_2026-11-19.json). AppLab dispone del bridge **REA CLI** (nessun MCP), del [test reale PASS su PE sintetico](https://github.com/riccardopinato/AppLab/actions/runs/44604806371) e del [pilota statico PASS sulla release pubblica Deskland Preview v0.1.3](https://github.com/riccardopinato/AppLab/actions/runs/44615407360) con 43/43 SHA pubblicati verificati; **fonte esterna E1/non CAP E3; processo [GOLDEN CERTIFIED PROCESS](https://github.com/riccardopinato/App-Factory-Core/blob/main/golden/governance/GOLDEN_REA_CLI_REVERSE_INTELLIGENCE_v1.txt) in Core Index v31 (non CERTIFIED GOLDEN)**, installer storico Deskland indisponibile e nessuna analisi binaria del file originale.



## 16/11/2026 — Audit specifico app × stelle: 197 interventi con due punteggi

[**Apri l'audit completo: 35 repository verificati documentalmente e 24 app/idee CAP-only**](STARS_750_AUDIT_APP_2026-11-16/00-INDEX.md). Include **59 schede, 197 interventi**, per ciascuno priorità P e fattibilità F /100, CAP esistenti, motivazione, fonte HEAD e distinzione stato. [Applicazioni A–M](STARS_750_AUDIT_APP_2026-11-16/01_APP_A_M.md) · [Applicazioni N–Z](STARS_750_AUDIT_APP_2026-11-16/02_APP_N_Z.md) · [Infrastrutture/Agenti](STARS_750_AUDIT_APP_2026-11-16/03_INFRA_AGENTI.md) · [App solo CAP, repo non verificato](STARS_750_AUDIT_APP_2026-11-16/04_CAP_ONLY_NO_REPO.md). La ricognizione NON è certificazione di runtime né modifica delle app; nessun nuovo ID CAP.


## 16/11/2026 — Nuove stelle GitHub: 737 pubbliche, 110 delta, 17 non coperte da precedenti dossier

[**Audit incrementale, 17 repository e crosswalk per app/CAP**](STELLE_750_DELTA_110_OSS95_AUDIT_2026-11-16.md). Tra le 110 nuove nel confronto con le 632 di ottobre, 89 erano già nell'audit curato OSS95 e 4 in altri lavori. Le 13 mancanti al contatore UI 750 non sono enumerabili via API pubblica. **Nessun nuovo CAP o Product Bible automaticamente modificato.**


## 09/11/2026 — Full scan Flutter (13 repo/1.467 Dart) e misure World Days

[**Audit completo e benchmark reale dei widget**](AUDIT_FLUTTER_COMPLETO_WORLD_DAYS_BENCH_2026-11-09.md) · [**Evidenze scanner JSON**](FLUTTER_FULL_SOURCE_SCAN_2026-11-09.json) · [**8 misure World Days JSON**](WORLD_DAYS_LIST_BENCHMARK_2026-11-09.json). GitHub Actions ha fatto checkout e scansione di **12 repo Flutter pubblici (1.390 Dart)** e **FrameLab privato (77 Dart)** in un runner separato. Nessun match dei pattern API legacy cercati; gli altri 573 indicatori sono solo REVIEW e non bug accertati. World Days: le liste sono eager, ma i paesi reali hanno massimo 4 record e il test CI non dimostra un rallentamento monotono; **P2 confermato il Dropdown Paese che va in overflow a 390px**, [issue #52](https://github.com/riccardopinato/World-Days/issues/52). Nessun codice app, Golden o stato CAP modificato; benchmark widget non equivale a profilo su dispositivo.

## 09/11/2026 — HTML.it Flutter: 37 lezioni / 12 pattern E0, audit mirato di 5 maxi-step

[**Audit operativo dei cinque maxi-step**](AUDIT_HTMLIT_FLUTTER_5_MAXISTEP_2026-11-09.md) · [**Registro crosswalk machine-readable delle 12 estrazioni**](HTMLIT_FLUTTER_REFERENCE_CROSSWALK_2026-11-09.json). Guida 2019–2020 come **learning/pattern reference**, codice commerciale non copiabile senza verifica della licenza (repo collegato senza LICENSE nel root). 12 riferimenti deduplicati rispetto ai CAP già registrati: **199 CAP / 441 associazioni invariati**, 0 Golden/donor promossi. Audit sorgenti campionato per Anna, Notes, World Days e adapter/location CamperBoss/TrailPath; possibile benchmark lazy-list mirato su World Days, nessun bug performance provato. Nessun codice app, Factory Core, dati, release o roadmap prodotto alterato. Incluso lo [scanner statico Flutter read-only](../../scripts/audit_flutter_antipatterns.py) con [4 test scanner](../../tests/flutter_antipatterns_test.py) e [test crosswalk](../../tests/htmlit_crosswalk_test.py) PASS, senza esecuzione sui checkout completi delle app.

## 08/11/2026 — Capability globale: 31 repository + crosswalk Vision Board senza promozioni

[**Riconciliazione incrementale**](CAPABILITY_SYNC_GLOBALE_2026-11-08_VB_NOTES.md): account owner **31/31 HEAD** verificati (**28 invariati, 3 diversi**, Notes unico app delta; Factory e archivio infrastruttura). Notes [PR #84](https://github.com/riccardopinato/Notes-Ecosistema/pull/84) aggiunge UI5 cinque tab, **flag default OFF**, CI exact-head PASS, physical pending; nessun CAP complesso promosso. Le **39 fonti Vision Board e 28 candidate VBE** si ricollegano a **12 CAP già registrate con 60 match**; nessuna CAP nuova né associazione o decisione prodotto variata. Rimangono **199 CAP / 441 associazioni / 48 app/idee**. Aggiornato SOURCE_INVENTORY per i tre HEAD cambiati, con archive self-reference esclusa dai consumer.


## 08/11/2026 — Stelle: audit incrementale, refresh fonti e ammissione prodotto (solo raccomandazioni)

[**Audit di ammissione delle 39 CAP / 56 associazioni**](AUDIT_AMMISSIONE_PRODOTTO_OSS95_39_CAP_2026-11-08.md) · [**Snapshot incrementale delle 95 fonti OSS**](OSS95_SOURCE_SNAPSHOT_2026-11-08.json).

Il comando pubblico `Stelle` ha riesaminato **95 repository curate** (non un elenco di stelle correnti autenticato: endpoint GitHub `user/starred` non accessibile). **85** timestamp di push invariati, **10** aggiornati, ma README blob **invariati in tutti e 10**. Non sono stati dimostrati nuovi contratti funzionali nel campione; il codice interno di ogni donor non è stato riesaminato integralmente. I **39 contratti E0** hanno ora raccomandazioni di ammissione per **56 associazioni app**, *separate* dalle decisioni ufficiali ancora `DA_VALUTARE`: **7** proporre approvazione, **10** accorpare, **11** rinviare, **3** bloccate e **8** fuori perimetro *come raccomandazioni CAP prevalenti*. Totale e stati ufficiali **199 CAP / 441 associazioni**, invariati. Nessun codice app, roadmap, provider, Golden o release modificati.


## 08/11/2026 — Formalizzate 39 nuove CAP E0 OSS95

**199 CAP, 441 associazioni app–CAP**. Aggiunte CAP-0161..CAP-0199 come PROPOSTA E0 e decisione per app DA_VALUTARE, non funzionalita implementate. Ogni CAP ha sei file kit, donor README OSS e controllo anti-duplicato. Le 160 CAP e 385 associazioni precedenti restano preservate; nessuna roadmap o app mutata.


## 08/11/2026 — Licenze delle 26 fonti REST NOASSERTION/UNKNOWN verificate

**[Analisi licenze 26/26](AUDIT_LICENZE_26_OSS95_2026-11-08.md)**: tutti i 26 repository rimangono nell'estrazione funzionale (90 associazioni repository–capability già presenti nelle 329 totali). Letti i file LICENSE/README reali: 7 permissivi con perimetri, 8 copyleft/misti, 8 source-available con restrizioni, 1 documentazione senza sorgente applicativo, 2 indici/componenti con condizioni separate. Il metadato GitHub `NOASSERTION` NON significa `MIT` o pubblico dominio. L'analisi delle funzionalità è consentita, il riuso di codice commerciale resta vincolato alla licenza del file preciso. Registro: 160 CAP / 385 associazioni / 39 candidate E0 invariati.


## 08/11/2026 — Audit approfondito su 95 repository OSS (ricerca capability)

**[Audit completo delle 95 fonti](AUDIT_COMPLETO_OSS95_CAPABILITY_2026-11-08.md)** · **[Atlas JSON repository→facets](AUDIT_OSS95_CAPABILITY_ATLAS_2026-11-08.json)** · 12 batch JSON di evidenze README/metadata + 6 README con percorsi non standard.

Risultato: **95/95 repository esaminate a livello documentazione e metadati, 329 associazioni funzionali, 47 CAP esistenti con nuove fonti incrociate, 39 famiglie candidate E0 non ancora ammesse come CAP numeriche**. Aggiornato il registro canonico con `oss95_research_intake` e `oss95_research_20261108`, senza mutare `app_states`, 160 CAP ufficiali, 385 associazioni o decisioni prodotto. `NOASSERTION` nelle licenze REST non vale clearance. Le 95 sono la lista selezionata nei tre pacchetti chat, **non** la lista autenticata delle stelle correnti. Donor/test/permessi, kit a sei file e roadmap restano gate separati. Le issue Notes #60 e catalogo #41 mantengono le condizioni di riconciliazione per lo stato tecnico.


## 08/11/2026 — Ricognizione stelle OSS e HEAD inventory 31/31

[Ricerca su 95 repository OSS candidati, deduplicazione per CAP e provenienza](RICERCA_STELLE_OSS_CAPABILITY_2026-11-08.md): 40+27+28 voci dai pacchetti selezionati in chat, non da una lista live autenticata delle GitHub Stars; 16 HEAD di riferimenti esterni fissati; 31/31 repository App Factory ricontrollati (27 invariati, 4 modificati). Aggiornato `SOURCE_INVENTORY.json` per la **sola evidenza inventariale**: registro canonico invariato a **160 CAP / 385 associazioni**. L'issue catalogo [#41](https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/issues/41) e la roadmap Notes [#60](https://github.com/riccardopinato/Notes-Ecosistema/issues/60) rimangono gate di riconciliazione; nessuna funzione OSS/import/CI device automaticamente promossa.


## Anna's Diary — Step 3 evidence crosswalk 74/74 (07/11/2026)

[Inventario 74 associazioni Anna e delta funzionali](AUDIT_ANNA_STEP3_RECONCILIAZIONE_2026-11-07.md): esaminate le classificazioni presenti nel registro su commit `1a57e33`; verificati su Anna `dc601002` CAP-0152 ricerca fuzzy bounded e CAP-0160 tagger TF-IDF locali **parziali**, CAP-0015 Cerca, CAP-0025 responsive, CAP-0069 screenshot gate e CAP-0067 release Web/native. Non sono state promosse capability complete o modificate le 74 righe/stati canonici. I futuri cambi JSON dovranno rigenerare tutte le viste e passare CI.

**Audit aggiornato 05/11/2026:** [Riconciliazione trasversale 31 repository / 160 CAP / 385 associazioni](AUDIT_360_RICONCILIAZIONE_2026-11-05.md). Le 385 righe sono stati di catalogo, non implementazioni certificate; le rettifiche di stato proposte vanno verificate e apportate nel JSON canonico prima di rigenerare le viste.


## Notes-Ecosistema — crosswalk esplorativo 88/88 (07/11/2026)

[Matrice Notes 88/88 con evidence-gate](AUDIT_NOTES_CAP_88_2026-11-07.md) · [CSV di audit (88 righe)](AUDIT_NOTES_CAP_88_2026-11-07.csv). Riconosce 16 SOURCE_REPORTED, cinque MVP parziali già presenti nel codice e altre evidenze puntuali; **nessuna modifica al registro canonico** prima dei gate dell'issue catalogo #41 e roadmap Notes #60. Gli stati generati non cambiano.

## GitHub Projects — dashboard interattiva

[Sincronizzazione unidirezionale, test pilota e procedura di attivazione](GITHUB_PROJECTS_MIRROR.md). Script `scripts/projects_sync.py`: verifica tutte le 48 app, primo test su 6 associazioni, estensione automatica all'intero catalogo soltanto dopo riscontro live e credenziali Projects autorizzate. Le schede e tutti i dati originali restano invariati.

## Priorità da fare vs già integrate

**[DA_VALUTARE.md](../DA_VALUTARE.md)** separa le capability ancora proposte da quelle da verificare e mostra **tutte le associazioni app-capability non integrate**, ordinate per Score di priorità e, a parità, per facilità. **Nessuna soglia 85/85 fissa:** valori diversi sono sempre inclusi; le soglie sono filtri applicabili solo su richiesta. **[GIA_INTEGRATI.md](../GIA_INTEGRATI.md)** elenca le implementazioni con prova puntuale (SHA/PR/CI dove disponibile). Il ranking globale qui rimane *storico/analitico* e non va usato per creare una coda di lavoro senza il filtro stati.

La rigenerazione è inclusa in `python3 scripts/build_catalog.py`; `--check` controlla che i due file non siano obsoleti.


**199 capability individuali, 48 app/idee beneficiarie e 441 associazioni app-capability**, ri-audit 04/11/2026 (audit iniziale + ricerche incrementali).

- [Classifica globale](CLASSIFICA_PRIORITA.md)
- [Matrice per app](MATRICE_APP.md)
- [Schede per singola app](PER_APP/) — tre tabelle operative per app: **Da valutare**, **Già integrati**, **Da verificare**, più **CSV** ricercabile su GitHub e ordinabile in Excel. Lo storico `PER_APP/<app>.md` rimane consultabile.
- [Stato implementazioni](STATO_IMPLEMENTAZIONI.md)
- [Schede individuali](REGISTRO_CAPABILITY/)
- [JSON canonico](REGISTRO_CAPABILITY.json)
- [199 kit tecnici](../13-KIT-INTEGRAZIONE/README.md) e [indice](../13-KIT-INTEGRAZIONE/INDICE.md)
- [Metodologia percentuali facilità](../13-KIT-INTEGRAZIONE/METODOLOGIA_FACILITA.md)
- [Audit fonti e copertura](AUDIT_TRASVERSALE_2026-11-01.md)
- [Ricerca r/BestGitHubRepos 01/11](RICERCA_REDDIT_BESTGITHUBREPOS_2026-11-01.md)
- [Hugging Face «to do»: 12 proposte Notes/Anna 01/11](RICERCA_HUGGINGFACE_TODO_NOTE_2026-11-01.md)
- [Seconda ricerca Hugging Face: altre 16 idee, #13–28](RICERCA_HUGGINGFACE_TODO_SECONDA_RICERCA_2026-11-01.md)
- [Terza ricerca Hugging Face: idee #29–44](RICERCA_HUGGINGFACE_NOTE_IDEE_29_44_2026-11-01.md)
- [Quarta ricerca Hugging Face: idee #45–56](RICERCA_HUGGINGFACE_NOTE_IDEE_45_56_2026-11-01.md)
- [Automazione incrementale](AUTOMAZIONE_E_REGOLE.md)
- [Anna NotebookLM: 15 idee -> 7 CAP nuove + 5 estensioni](RICERCA_ANNA_NOTEBOOKLM_2026-11-02.md)

## Regole

**Una capability = un ID stabile.** Una stessa capability puo essere esistente in un'app e solo candidata in un'altra; registrare sempre `app_states` distinti. In caso di feature assente dal coding repository, non dedurre una mancanza dalle sole parole della roadmap.

**Nuova app**: registrarla in 01-PORTAFOGLIO / 11-NUOVE-IDEE secondo lo stato, poi aggiungere l'ID repository come consumer delle capability esistenti; creare CAP nuovo solo per una responsabilita realmente distinta. Non duplicare schede o cambiare gli ID. Le nuove app NON ereditano automaticamente dati, permessi, acquisti o componenti proprietari.

**Stato**: SOURCE_REPORTED non e SOURCE_VERIFIED, CI PASS non e device PASS. Per promuovere occorrono SHA, path, test e in presenza di native/device il risultato fisico. Le dichiarazioni storiche non prevalgono sulla roadmap/codice corrente.

**Scoring**: valore 35%, riuso 25%, fattibilita 20%, evidenza 10%, rischio basso 10% (fattori 1-5). Le classi P1/P2/P3 (P1 >=92; P2 79-91; P3 <79) sono indicative e separate dalla severity bug P0-P3 del Factory Master.

**Licenze**: ogni API/repo/modello esterno richiede licenza ToS costi footprint privacy e commercial-use gate al momento dell'integrazione; solo ispirazione se non copiable. Questo archivio non autorizza alcuna nuova AI o backend.

## Audit totale Anna's Diary (61/61)

[Rapporto di compatibilita sorgente](../13-KIT-INTEGRAZIONE/ANNA_FULL_AUDIT_61_2026-11-01.md) con schede per ogni CAP. Nella [tabella Anna](PER_APP/Agenda-per-Anna.md) sono aggiunti Esito sorgente e Analisi compatibilita, oltre alla facilità percentuale, senza promuovere alcuna capability a runtime certificato.

## Colonne per-app

Ogni tabella delle app presenta Score, **Facilita integrazione (%)**, **Descrizione breve**, **Kit tecnico** e l'evidence ladder. Le percentuali sono stime preliminari per singola app e si aggiornano nel JSON. I kit sono al livello 1, senza codice donor copiato o licenza verificata nel kit.

## Aggiornamento e verifica

`python3 scripts/build_catalog.py` genera pagine e schede. 
`python3 scripts/build_catalog.py --check` controlla che nulla derivi da un JSON obsoleto.
Le PR sono validate tramite GitHub Actions. Il monitoraggio inter-repository usa un task ChatGPT con accesso GitHub esplicitamente autorizzato: il token `GITHUB_TOKEN` di questo repository **non ha** accesso ai repository privati altrui. Aggiornamento programmato = differito al prossimo controllo, non webhook istantaneo.

## Estensione NotebookLM 02/11/2026

Le sette nuove CAP sono **PROPOSTA**, non integrazioni. La classifica originale di 15 idee conserva priorità editoriali P1/P2; il ranking tecnico CAP impiega un'altra formula e può assegnare P3 a proposte con rischi o scarsa evidenza. La vecchia matrice 61/61 di Anna è uno **snapshot storico**, non include le nuove candidature.

## Audit Anna's Diary — 03/11/2026

[Stati CAP riconciliati con evidenze e Factory Golden Index v26](AUDIT_ANNA_CAP_2026-11-03.md). Fonte autonoma del prodotto: Anna Product Bible, Roadmap, commit e CI. Non equivale a QA su dispositivo o release.

## Score Golden v28 — 04/11/2026

[Rapporto audit completo](AUDIT_RIPRIORITIZZAZIONE_GOLDEN_V28_2026-11-04.md); due CSV includono ogni CAP e associazione, anche invariata.

## Audit ML23 / Golden reuse — 04/11/2026

[23 algoritmi mappati a 160 CAP](./AUDIT_GOLDEN_ML_23_ALGORITMI_2026-11-04.md) e [grafo dipendenze](CATENE_MOTORI_ML_2026-11-04.json). Questa e catalogazione E0, non codice certificato.

## Audit ML10 secondo lotto — 04/11/2026

[Audit profondo di 10 famiglie on-device, crosswalk CAP e percorsi Donor/Golden](ML10_AUDIT_DONOR_GOLDEN_2026-11-04.md). Nessuna CAP duplicata: i modelli sono tecniche alternative/estensioni per capability già censite. [Core PR #71](https://github.com/riccardopinato/App-Factory-Core/pull/71) ha integrato due reference engine pure Dart: [Dart CI main SUCCESS](https://github.com/riccardopinato/App-Factory-Core/actions/runs/41833497699). Sono verificati in Core, **non** donor di un'app consumatrice né Golden. [Gate E5/Golden #72](https://github.com/riccardopinato/App-Factory-Core/issues/72). Il registro 160 CAP / 385 associazioni resta invariato.

## Full-scope ML10 capability re-audit — 04/11/2026

[Audit ricalcolato di tutte le 160 CAP e 385 associazioni per 48 app](AUDIT_COMPLETO_ML10_2026-11-04.md) con [CSV integrale per capability](AUDIT_COMPLETO_CAP_ML10_2026-11-04.csv), [CSV integrale per app](AUDIT_COMPLETO_APP_ML10_2026-11-04.csv), motivazione individuale nel registro canonico e viste per-app rigenerate. Le variazioni sono evidence-gated, non automatiche né probabilità di successo. [Core P1–P3 #73](https://github.com/riccardopinato/App-Factory-Core/pull/73) matematici PASS; modelli Vision/Audio ancora bloccati su diritti, modello e QA. Golden v28 non promosso.

## ML10: implementazioni consumer e P3 model gate — 04/11/2026

- [Ammissione scoped postmerge Notes #57 e TasteAI #2](ML10_CONSUMER_POSTMERGE_2026-11-04.md). Il registro canonico conserva 160 capability e 385 associazioni; CAP-0116 Notes ora SOURCE_REPORTED con stima di facilità 85%, ma merge reversibile e dispositivi non sono certificati.
- [Analisi dei modelli Vision/Audio (EfficientNet-Lite0 e YAMNet)](ML10_MODEL_SCREENING_2026-11-04.md): ricerca P3 con fonti provider, **non** modello licenziato/distribuito.
- [Audit completo con delta prima/dopo](AUDIT_COMPLETO_ML10_2026-11-04.md) e [secondo lotto tecnico](ML10_AUDIT_DONOR_GOLDEN_2026-11-04.md). Ogni stato per app deve restare distinto dal grado di evidenza E3/E4/E5.

## Anna's Diary — Audit delle 58 voci DA_VERIFICARE (04/11/2026)

[Audit trasversale su 58 capability e decisione individuale](AUDIT_ANNA_58_DA_VERIFICARE_2026-11-04.md), basato su [Anna main@ab5360b78187a643e2b101be21e6951441406059](https://github.com/riccardopinato/Agenda-per-Anna/tree/ab5360b78187a643e2b101be21e6951441406059), Core Master v27 / Golden Index v28 @8052b45b771bf3c5694fc6dd8d037bd83233b37a e fonti Donor/Golden pertinenti. Sei sole candidature `PROPOSTA / PARTIAL_REUSE` ammesse **alla valutazione di prodotto** (CAP-0092, 0093, 0101, 0120, 0145, 0147); 52 rimangono da verificare, otto restano integrate. [Da valutare Anna](PER_APP/Agenda-per-Anna/DA_VALUTARE.md) · [Da verificare Anna](PER_APP/Agenda-per-Anna/DA_VERIFICARE.md). Nessuna modifica alla roadmap/prodotto, punteggi, stati tecnici, codice app o Golden.

## 13/11/2026 — Design reference intake (solo ricerca)

[Crosswalk e priorità di audit per 66 nuovi riferimenti](DESIGN_INTAKE_RIUSO_2026-11-13.md) · [changelog dedicato](CHANGELOG_DESIGN_INTAKE_2026-11-13.md). 77 invii; 11 SHA-256 duplicati; nessuna modifica al registro canonico CAP (199 record secondo il JSON corrente), a kit/score/stati app o alle viste generate. Gestire tutto come REFERENCE_ONLY finché licenze, codice e prove non siano verificate.

## App ↔ Stili: navigazione molti-a-molti

[Matrice di compatibilità grafica per 19 app](MATRICE_VISUAL_APP_STILI_2026-11-13.md) con 28 famiglie e 99 immagini uniche. Ogni stile può essere usato in più app e ogni app può adottare più stili; i legami sono proposte, non implementazioni. Il record relazionale completo è conservato nel repository Design-App, senza duplicare gli asset.
