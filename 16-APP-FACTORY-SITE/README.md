# App Factory Control Center — snapshot derivato

La dashboard HTML locale usa il JSON in `data/snapshot.json` come input pubblico **read-only**. Non è il catalogo canonico e non contiene credenziali. L'archivio autorevole resta nei repository App-Factory-Core e Idee-app-Archivi-riferimenti; le decisioni per-app rimangono nelle rispettive Product Bible e roadmap.

**Aggiornamento 29/11/2026:** il pulsante «Aggiorna» e il caricamento iniziale rileggono **tre dataset** GitHub (`snapshot.json`, `deploy_hub.json`, `context_fleet.json`) senza crearne nuovi. Il dataset generale contiene HEAD verificati il 29 novembre per 37 repository pubblici; i CAP/Golden, Passport e metriche editoriali derivano ancora dal catalogo dell'**8 novembre**. Le due date sono esposte separatamente nel sito: generare un nuovo snapshot non certifica retroattivamente i record storici. Il task autonomo «App Factory — Deploy Hub» controlla il registro ogni giorno; il vecchio task trasversale 10x rimane disattivato. Per aggiornare effettivamente i dati remoti serve una riconciliazione verificata tramite PR e CI, non basta F5.

## Workflow Context Sync (11/11/2026)

Il [registro separato `data/context_fleet.json`](data/context_fleet.json) copre 35 slot, espone soltanto i 32 repo pubblici e anonimizza gli altri tre. La vista **Repository** nel file [src/index.html](src/index.html) mostra lo stato workflow, HEAD osservato, run e PR bot con filtri; i dati manuali `localStorage` e la snapshot precedente non sono modificati. [`scripts/context_fleet.py`](../scripts/context_fleet.py) applica validazione offline e riconciliazione **solo da ricevute reali con URL**, preservando la cronologia append-only. `python3 -m unittest discover -s tests -p context_fleet_test.py -v` è in CI.

**Non è aggiornamento real-time:** dati della fotografia osservata, nessun cron di refresh aggiuntivo, nessuna attivazione remota del Site/Vercel dimostrata. L'eventuale deploy segue controlli separati. **Non sostituisce** `data/snapshot.json` né il catalogo CAP.

**Schema:** `schemaVersion: 1`, `generatedAt`, `sourceRepository`, `catalog_source_sha`, `factoryBaseline`, `completeness`, `data`. Ogni record supportato mantiene origine URL, SHA, orario di consultazione, stato di evidenza. `data.capabilityCounts` rappresenta **associazioni app×CAP**, non il numero di capability uniche. `data.repoObservations` registra veri commit GitHub osservati; main HEAD non certifica comportamenti o release.

**Regola di prova:** SOURCE_REPORTED non significa implementato; SOURCE_CONFIRMED non significa CI; CI non significa device PASS; device PASS non significa Store Ready. Non dedurre certificazioni senza prove puntuali e separate. La versione iniziale dichiara copertura CAP parziale; per copertura integrale usare il registro canonico JSON, non inventare record.

**Protezione dati manuali:** il Site sovrappone ai record sorgente le proprie modifiche locali e conserva il registro delle modifiche. Le sovrascritture GitHub non si propagano nei dati manuali. I dati locali restano nel browser e possono essere esportati con backup JSON; non sono sincronizzati fra dispositivi.

**Consegne/policy:** solo Chat, mai Work; Flutter come default nuovi progetti mobile; codice completo e APK quando applicabile; branch/PR, exact-head CI e gate di verifica rispettati.

**Riservatezza:** questo repository è pubblico. Non aggiungere informazioni private, segreti, token o dati sensibili al JSON. Se una fonte non è condivisibile pubblicamente, registrare solo metadati non sensibili o bloccare l'esportazione.


## Donor & Golden — Site v2 · 8 novembre 2026

Il sorgente HTML della pagina ora è versionato in [src/index.html](src/index.html), invece di vivere soltanto in un deployment Vercel senza Git link. Il dataset pubblico [data/snapshot.json](data/snapshot.json) si basa su Factory Golden Index **v29** al commit `5a34d12f826d0de8cef223036cc074b9dbdaff4d`.

La sezione Donor & Golden presenta **61 Golden ufficiali (inclusi draft/processi)** e **20 Passport per capability** da **17 donor**; **9** Passport E3 nuovi, **2** Golden E5 a perimetro ristretto. Nel catalogo CAP sono conservate **199 CAP e 441 associazioni su 48 app/idee**. Il loro stato non equivale a dispositivo/test release.

**Storico e dati manuali:** la chiave localStorage `appfactory-control-center-v1` non cambia. `syncGitHub` importa i record Golden/Capability e i Passport in sola lettura; i record protetti manualmente continuano a prevalere. Evitare reset dello storage e sostituzioni distruttive. I donor fanno parte della snapshot pubblica; nessuna chiave GitHub/Vercel nel browser. Filtri client-side senza round-trip verso GitHub.

**Gate:** `python3 -m unittest discover -s tests -p site_snapshot_test.py -v`; workflow [App Factory Site snapshot](../../.github/workflows/app-factory-site-snapshot.yml). Deploy Vercel tramite HTML statico (attuale progetto senza Git repository collegato) dopo la PR/CI, con check del dominio produttivo.


## Certificazioni E3 incrementali (08/11/2026)

[Sei donor storici verificati](SYNC_DONOR_E3_2026-11-08.md) da App-Factory-Core PR #87; la snapshot ora contiene 15 E3 puntuali. È sufficiente la sincronizzazione dati GitHub, senza nuovo deploy HTML né reset dello storico manuale.

## Deploy Hub — registro distribuzioni del 29 novembre 2026

Il menu **Deploy Hub** usa `data/deploy_hub.json`, proiezione pubblica separata dal catalogo CAP/Golden e dal grande `data/snapshot.json`. Include i **37 repository pubblici** accessibili, **13 link Web** documentati o READY da Vercel e **10 risorse Android** (APK GitHub Release e artifact Actions): non sono dati di device QA o Play Store.

Il file distingue esplicitamente `VERCEL_READY` (stato del provider, non prova dell'accesso pubblico), `DOCUMENTED_TARGET` (URL documentato, non ricollaudato), `GITHUB_RELEASE_ASSET` (asset APK recuperato dalla API GitHub), `ARTIFACT_EXISTS` (ZIP Actions soggetto a scadenza) e `HISTORICAL_LINK_UNVERIFIED`. Gli artifact non vengono presentati come link APK diretti; la loro data di scadenza è riportata. Le pagine `Releases` e `Actions` sono link navigazionali, non prove di download.

Il sito recupera il JSON pubblico da GitHub a ogni apertura e col pulsante «Rileggi registro»; **non altera il localStorage** esistente `appfactory-control-center-v1` né promuove automaticamente gli stati del catalogo. Il refresh del JSON richiede dati verificabili, PR/CI e le regole del Master corrente. Repository privati, token e dati sensibili sono esclusi.

Test: `python3 -m unittest discover -s 16-APP-FACTORY-SITE/tests -p 'test_*.py' -v`.

## Correzione freshness e produzione — 29 novembre 2026

La data dell'ultimo **controllo del browser** (`lastRemoteSync.fetchedAt`), la data **generazione snapshot** (`generatedAt`), la data degli **HEAD GitHub** (`repoObservedAt`) e la data del **catalogo CAP/Golden** (`catalogAsOf`) sono entità distinte e non intercambiabili. Il pulsante di aggiornamento consulta tutti i tre JSON, visualizza il risultato e non promette un nuovo audit. Preservare per-record provenance e localStorage.

La prima correzione è anche un problema di distribuzione: il dominio `app-factory-control-center.vercel.app` era associato a una vecchia release **production** di novembre, mentre la versione con Deploy Hub era stata pubblicata solo in **preview**. Il fix va rilasciato sul dominio production del progetto esistente e controllato con un deploy `target=production`, senza aprire un secondo sito.

Test specifici: `python3 -m unittest discover -s 16-APP-FACTORY-SITE/tests -p 'test_*.py' -v`.

## Sync Health — controllo automatico quotidiano e audit integrale

Dal **29 novembre 2026** la stessa attività ChatGPT «App Factory — Control Center Auto Sync» (già «App Factory — Deploy Hub») resta abilitata alle **08:00 Europe/Rome**, senza task duplicati. Ogni esecuzione controlla HEAD/PR/CI/link Web/APK/Context Fleet. Alla prima esecuzione finché manca una ricevuta di audit completo, poi ogni domenica, avvia la riconciliazione di portfolio, CAP, roadmap, Golden, donor, idee e blocchi.

L'output derivato [`data/dashboard_sync_status.json`](data/dashboard_sync_status.json) espone **date per sezione, provenienza e stato**. `PENDING` indica che un audit automatico completo **non è ancora dimostrato**; `HISTORICAL` significa che i dati non sono stati riletti integralmente dalle rispettive fonti, indipendentemente da quanto recente sia lo snapshot Web. Non convertire `OBSERVED` in certificazione di app/feature/QA. Eventuali verifiche parziali e checkpoint devono essere pubblicati senza proclamare FULL_AUDIT_COMPLETE. Nella Panoramica del sito una tabella rende visibili questi stati.

La dashboard è client-side e rilegge i JSON GitHub, ma **il browser non esegue audit né scrive i repository**: lo fa l'automazione nelle esecuzioni effettive secondo PR/CI/gate, segnalando blocchi. Il file di stato pubblico non contiene repository privati, token o dati sensibili. Non sovrascrive i dati manuali in `localStorage`.

## Audit integrale delle schede e selettore tipografico — 29 novembre 2026

[Rapporto completo e verificabile](AUDIT_CONTROL_CENTER_2026-11-29.md). La dashboard legge il JSON aggiornato e ora mostra **29 progetti** (compresi 9 repository prima assenti), **37 repository pubblici** con HEAD osservati, **199 capability / 441 associazioni** confrontate con registro canonico, **63 Golden** dal Registry v31 del 27 novembre, **20 Passport donor**, **32 idee** (di cui 25 aggiunte da Inbox), e la **coda 10x da 57 task** (35 VERIFIED nel perimetro di fonte, 21 PLANNED, 1 BLOCKED) letta senza sovrascrivere la roadmap locale.

Il **font globale** ha un selettore in alto e in Impostazioni: 100%, 115% predefinito, 130%, 145%, applicato con custom property CSS e preferenza persistente nella vecchia chiave di `localStorage`. Il cambio è reversibile, non reinizializza il database e non sposta automaticamente gli stati delle attività.

Il registro `data/dashboard_sync_status.json` marca l'operazione **PARTIAL**: tutte le sezioni sono state ispezionate e riconciliate con le relative fonti pubbliche, ma il catalogo CAP conserva le prove dell'08/11, i Passport le prove originali, e Context Fleet non ha nuovi run attestati oltre l'11/11. Lo snapshot di oggi non certifica test di dispositivo, Store Ready o l'esecuzione di una schedulazione automatica. Il deploy Vercel sul dominio di produzione richiede un passaggio separato e verifica finale.

## Delta 15/12/2026
Golden registry reconciled to v32 (64 entries); CAP/Passport/HEAD dates unchanged. Context Fleet remains 35 observed slots, with dynamic validation for future verified scope changes. Deploy Hub retains expired links as historical and records two replacement CI artifacts, not equivalent signed releases. No live deploy or fleet runtime certification.

## CI consolidation — 15/12/2026
The existing Site snapshot validation workflow (`.github/workflows/site-snapshot.yml`) now owns both previous suites, including JSON provenance, Deploy Hub, browser JS syntax, site regression tests and Context Fleet validation. Path filters include both root regression files and the fleet validator. The former app-factory-site-snapshot workflow is retired. Historical CI links remain valid. No change to deployment or fleet runtime authority.

## Provenienza CAP / Dashboard Sync Health — 15/12/2026
Registro CAP aggiornato al 2026-12-10, pin `9c61f77a5b3e81f4bea71d52f3419ff4e7fd9057`; 199 CAP, 441/441 associazioni e campi proiettati identici. Aggiornati i riferimenti di provenienza, non le evidenze consumer. `catalogAsOf` conserva la fotografia storica delle evidenze (08/11), `catalogRegistryUpdatedAt` e `catalogCheckedOn` distinguono data del registro e confronto. Sync Health allineato al delta Golden/Deploy/CAP; nessun audit completo o esecuzione automatica dichiarati. Context Fleet runtime e protezione main restano in manutenzione, bloccati rispettivamente da accesso cronologia e permessi amministrativi.
