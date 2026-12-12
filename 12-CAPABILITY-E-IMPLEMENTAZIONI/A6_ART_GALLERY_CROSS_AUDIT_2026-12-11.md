# A6 — Audit incrociato Art Drift ↔ GalleryDrift

**Data:** 11 dicembre 2026. **Factory baseline invariata:** `App-Factory-Core@0e05783c15be1537b01661ffe9474075190777fc` (Master v27, Golden Index v32). **Ledger canonico dei dieci finding:** [A6_ART_GALLERY_CROSS_AUDIT_2026-12-11.json](A6_ART_GALLERY_CROSS_AUDIT_2026-12-11.json). Questo è un audit scoped, non collaudo fisico.

## Sorgenti e CI: SHA esatti

| Repo | main osservato, 11/12 | CI stesso commit | Ambito |
|---|---|---|---|
| [ArtDrift-Infinite-Art-Gallery](https://github.com/riccardopinato/ArtDrift-Infinite-Art-Gallery) | `55e847a9fc2da8c65597e4bcc0003312f03875d4` (5.750 blob, tree non troncato) | [Android / analyze / test / ARM64 — run 48773701226: PASS](https://github.com/riccardopinato/ArtDrift-Infinite-Art-Gallery/actions/runs/48773701226) | Source/test e package condiviso, non diritti/media/device |
| [GalleryDrift](https://github.com/riccardopinato/GalleryDrift) | `a55e315a45e266caeec100d505a8005a545171c9` (54 blob, tree non troncato) | [Consumer Android — run 48762701358: PASS](https://github.com/riccardopinato/GalleryDrift/actions/runs/48762701358) | Consumer sul vecchio pin, non CI di upgrade |

L'inventario dei tree è integrale; la lettura dei file e dei test è **mirata**, non esaustiva. Nessun dispositivo fisico, Store o distribuzione è stato certificato.

## Compatibilità Drift Core — verdetto

- **Fonte canonica:** `riccardopinato/ArtDrift-Infinite-Art-Gallery/packages/drift_core`; Art usa `path: packages/drift_core`; Gallery usa dependency Git `ref: 564396436d7b6d185b1bcf219ff7d00735b2b91d`. Il codice non è duplicato.
- **Verifica immutable Git-tree:** package Gallery pin = `fdadea8e41e20fd60e42112ca9ef2a6ff1561f2d`; package Art HEAD = `afc6fb44cef134f2cd82bc7a72fa200cbad48c55`. Questo secondo tree è **identico** al package nel commit `39104da720c3a692d39d59e5be285cb3f3ac429f` (ultimo commit che ha toccato il Core).
- **Delta effettivo:** `drift_canvas.dart`, `world_layout.dart` e nuovo test `fasttrack_source_aspect_world_test.dart`. Art aggiunge `AspectMasonryWorld` con `itemAspects` e `masonryColumnWidth` **opzionali**, che attivano altezza/proporzioni delle opere. `GalleryDrift/lib/main.dart` costruisce ancora `DriftCanvas<AssetEntity>` **senza** `itemAspects`; nel Core recente `itemAspects == null` mantiene l'implementazione `InfiniteWorld` legacy per visible/priority/hit-test.
- **Decisione:** `SOURCE_COMPATIBLE_FALLBACK` per il percorso default, **NON `UPGRADE_VERIFIED`**. Nessuna modifica automatica del pin: prima PR consumer separata con `39104da...` (non la punta mutabile di `main`), analyze/test/build Android exact-head, golden visuali, camera persistita, pan/zoom/culling e benchmark memoria su telefono.

Riferimenti: [constructor e fallback del Core](https://github.com/riccardopinato/ArtDrift-Infinite-Art-Gallery/blob/55e847a9fc2da8c65597e4bcc0003312f03875d4/packages/drift_core/lib/src/drift_canvas.dart), [layout](https://github.com/riccardopinato/ArtDrift-Infinite-Art-Gallery/blob/55e847a9fc2da8c65597e4bcc0003312f03875d4/packages/drift_core/lib/src/world_layout.dart), [consumer](https://github.com/riccardopinato/GalleryDrift/blob/a55e315a45e266caeec100d505a8005a545171c9/lib/main.dart), [test Core](https://github.com/riccardopinato/ArtDrift-Infinite-Art-Gallery/blob/55e847a9fc2da8c65597e4bcc0003312f03875d4/packages/drift_core/test/fasttrack_source_aspect_world_test.dart).

## Riconciliazione completa A4 → A6: 10 finding

| ID | App | Nucleo presente sul main | Confine esatto |
|---|---|---|---|
| A4-017 | Art | Cataloghi musei e contenuti editoriali in sei lingue, **CAP-0042** parziale | Diritti e copertura offline non certificati; CAP/app **non ammessa** senza decisione prodotto |
| A4-018 | Art | Core canvas infinito, zoom/pan, world/culling, nuovo masonry opt-in | Nessuna duplicazione del Core; QA Gallery aggiornato separato |
| A4-019 | Art | Doppelgänger quiz e test UI | Revisione coppie, provenienza e resa su device aperte |
| A4-020 | Art | Ricerca musei on demand e filtri fonte/diritti | Non implica disponibilità di ogni museo o immagine |
| A4-021 | Art | **Solo PR #136**, non in main | Pilota editorial-only su **100 record Walters già esistenti, 600 slot locali**; nessuna pubblicazione |
| A4-022 | Gallery | Canvas foto selezionate con Core Git pin | Nuovo Core non ancora installato e testato come consumer |
| A4-023 | Gallery | `AlbumPager` lazy e test oltre 800 elementi in vista cartella | Canvas base tuttora con bootstrap limitato: full catalog è PR #12 |
| A4-024 | Gallery | Preferenze per cartelle, preferiti, lingua, controlli accesso | QA permessi parziali, SD/OEM, revoca su telefono |
| A4-025 | Gallery | Ricerca nome/cartella + label ML Kit opzionali | Non riconoscimento Lens/open vocabulary; accuratezza reale non misurata |
| A4-026 | Gallery | **Solo PR #12**, non in main | Cestino Android MediaStore, paginazione integrale, WorkManager; QA distruttiva e background aperte |

## Verifica delle due PR

**[Art Drift #136](https://github.com/riccardopinato/ArtDrift-Infinite-Art-Gallery/pull/136)** — Draft, non mergiata; head `401569956bbe18817e6c93c0a26979b2913c19e5`, confronto con main: **7 commit avanti / 6 indietro**, `mergeable=false`; tre file nuovi: adapter Python, test e workflow. [CI editoriale su head: PASS](https://github.com/riccardopinato/ArtDrift-Infinite-Art-Gallery/actions/runs/46654306086), [CI Android su head: PASS](https://github.com/riccardopinato/ArtDrift-Infinite-Art-Gallery/actions/runs/46654305928). Il test usa un motore Factory esterno pinnato; la modifica non tocca `drift_core`, catalogo runtime o immagini, e l'adapter pone `approvedForRuntime:false`. **Rebase e nuovo exact-head CI prima di considerare un merge**; no diritto immagine/publication implicita.

**[GalleryDrift #12](https://github.com/riccardopinato/GalleryDrift/pull/12)** — Draft, non mergiata; head `2504a1f7e5fc001e0dbce9de49e72834705454cf`, confronto con main: **16 commit avanti / 11 indietro**, `mergeable=false`. [CI Android su vecchio head: PASS](https://github.com/riccardopinato/GalleryDrift/actions/runs/45016988163), non prova compatibilità post-rebase. Il diff introduce `MediaStore.QUERY_ARG_MATCH_TRASHED`, `createTrashRequest` / `createDeleteRequest` con consenso OS, UI di conferma; job WorkManager per foto selezionate, indicizzazione locale ML Kit e file JSON v2; primi test Dart per paging, ricerca e backup. **Blocchi**: QA fisica restore/eliminazione definitiva/denial/SD/limited access; workload su 5.060+ media, background/reboot, precision-recall, memoria/termica; verificare l'impostazione `enabledKey`: `getBool(...) != false` rende l'indicizzazione automatica **attiva di default** per le cartelle selezionate e richiede decisione privacy/prodotto. Non usare il PASS della vecchia PR per promuovere funzioni su main.

## Registro canonico e gate

- Aggiornati i due record in `SOURCE_INVENTORY.json` a HEAD e CI osservati, mantenendo immutate le prove A4 storiche.
- Aggiornata **solo la scheda CAP-0042** con `a6_artdrift_research_crosswalk` (Art source/test, scopo parziale, nessuna ammissione); metadata globale `a6_cross_repo_audit` collega tutte le 10 evidenze.
- **199 CAP e 441 coppie app/CAP invariati**. Nessun nuovo consumer Art/Gallery inserito in `app_states` o in Product Bible, nessuna capacità P2P/riconoscimento visivo universale inventata.
- **Non modificati** Core, sorgenti delle app, PR #136/#12, permessi, dataset pubblicati, APK o Golden. Merge di questo audit non autorizza il merge delle PR applicative.

**Passo di chiusura A6:** CI exact-head di questo registro PASS, review della PR audit e solo allora merge; in seguito pianificare rebase separati delle due PR e upgrade Core consumer con test fisici.

### Compatibilità validatori storici

Il ledger A4 del 10/12 conserva i suoi SHA originali e non è riscritto. Siccome `SOURCE_INVENTORY.head_sha` viene aggiornato agli HEAD A6, `scripts/a4_scoped_audit.py` accetta il nuovo stato **solo** quando `a6_review.previous_inventory_sha` coincide con l'A4 originale e il nuovo HEAD/CI coincide esattamente con il ledger A6. Un HEAD modificato arbitrariamente continua a fallire. [Regression](../tests/capability_a4_test.py) e [test A6](../tests/capability_a6_test.py) vengono eseguiti in CI.

La [PR di compatibilità GalleryDrift #30](https://github.com/riccardopinato/GalleryDrift/pull/30) è **Draft e non mergiata**, modifica soltanto il pin Git del Core e la provenienza. Il suo CI exact-head, quando disponibile, deve essere distinto dalla prova fisica di gestures/memoria.

## A6.1 — Accettazione cross-PR (11/12/2026, verifica dopo A6)

**[GalleryDrift #30](https://github.com/riccardopinato/GalleryDrift/pull/30)**: **CI exact-head PASS** [run 48774957539](https://github.com/riccardopinato/GalleryDrift/actions/runs/48774957539) sul commit `76e851a9c62a1bd2c5fbb1aa84b17c08a918b300`. PASS verificati: dipendenze Git Core `39104da...`, analyze, test Flutter, build APK ARM64, controllo ABI/dimensioni, firma interna e ispezione DEX source-only. **Nessun merge; Gallery main rimane su `564396...`**. La compatibilità di compilazione/test consumer ora è verificata; **camera persistita, pan/zoom, culling, memoria e grandi album devono essere collaudati fisicamente** prima di promuovere il pin. La PR resta Draft.

**[GalleryDrift #12](https://github.com/riccardopinato/GalleryDrift/pull/12)**: Draft, `mergeable=false`, non in main. Gate prima del merge:
1. Risolvere divergenze/conflitti col main attuale, ispezionare tutto il diff nativo.
2. Nuova CI analyze/test/APK exact-head **dopo** la riconciliazione.
3. Collaudo fisico del cestino MediaStore: consenso sì/no, ripristino, cancellazione definitiva, accesso limitato, SD/OEM, limite selezione.
4. Su almeno **5.060 media**, misurare scansione completa, indicizzazione background/reboot, limiti batteria/termica, precision e recall della ricerca.
5. Decisione privacy/prodotto: `BackgroundIndexer.enabled() => getBool(enabledKey) != false` rende l'indicizzazione **abilitata di default** per gli album selezionati. Chiarire consenso, controllo esplicito, avvisi e comportamento prima di una release.

**[Art Drift #136](https://github.com/riccardopinato/ArtDrift-Infinite-Art-Gallery/pull/136)**: Draft, attualmente `mergeable=true` ma indietro di sei commit rispetto al main nello snapshot di confronto. Gate:
1. Riconciliare la branch con main e riverificare il diff **solo adapter, test, workflow**.
2. Nuove CI editorial-delta e Android exact-head sul ramo aggiornato, inclusa dipendenza Factory pinnata.
3. Tenere il risultato come **pilota source-only non pubblicante**: 100 record Walters già presenti e 600 slot di lingua, senza certificazione diritti, nuovi musei o incremento runtime.
4. Prima di eventuale pubblicazione: revisione fonti e traduzioni, diritti immagini individuali, approvazione editoriale e QA prodotto.

**Merge gate A6.1:** la PR catalogo #205 può essere unita con check exact-head verdi e review non bloccanti. Questo merge non approva #12/#136/#30, non aggiorna il Core in Gallery main e **non cambia 199 CAP / 441 associazioni**. [Ledger dei blocchi per PR](A6_ART_GALLERY_CROSS_AUDIT_2026-12-11.json).

## A6.2 — Due PR riallineate ai rispettivi main (11/12/2026)

**[Art Drift #136](https://github.com/riccardopinato/ArtDrift-Infinite-Art-Gallery/pull/136)** — merge-commit di riconciliazione `081383362b0922bb9cb61b63f5f6d25e63bf0437` con genitori vecchio head `4015699...` e main `55e847a...`. Diff contro main: **solo 3 file nuovi** (workflow, adapter, test), 0 commit indietro, PR ancora Draft. [CI editoriale Delta](https://github.com/riccardopinato/ArtDrift-Infinite-Art-Gallery/actions/runs/48800586712) PASS; [museum-only no deploy](https://github.com/riccardopinato/ArtDrift-Infinite-Art-Gallery/actions/runs/48800586650) PASS. [Android](https://github.com/riccardopinato/ArtDrift-Infinite-Art-Gallery/actions/runs/48800586680) e [Web](https://github.com/riccardopinato/ArtDrift-Infinite-Art-Gallery/actions/runs/48800587002) sul nuovo head vanno verificati in conclusione. Nessun aggiornamento catalogo runtime o GalleryDrift.

**[GalleryDrift #12](https://github.com/riccardopinato/GalleryDrift/pull/12)** — merge-commit `2152624cc0abd46e3137ec474dbd6169bdc3a33c` con genitori vecchio head `2504a1f...` e main `a55e315...`. Diff contro main: **27 file** (tutti gli scope PR conservati), 0 commit indietro, PR ancora Draft. Conflitti risolti esplicitamente in quattro file:

- `README.md`: preservati disclosure Play, firma e privacy del main; appendice scope Draft.
- `lib/screens/photo_detail.dart`: mediaVersion/video viewer del ramo, **più prefetch AlbumPager** del main.
- `lib/widgets/local_photo.dart`: overlay video del ramo, **più limiti decode 420/1200** e helper test del main.
- `pubspec.yaml`: version 0.3.5+9 e dipendenze del ramo, **pin Core originale main `564396...` conservato**; upgrade `39104da...` rimane isolato nella PR #30.

[CI Gallery Android](https://github.com/riccardopinato/GalleryDrift/actions/runs/48800789622) in verifica; [preflight paperwork](https://github.com/riccardopinato/GalleryDrift/actions/runs/48800789565) PASS (non Play). Restano test fisici del cestino e accesso limitato, oltre 5.060 media, background/batteria, precision-recall e scelta esplicita sul default-on ML Kit. **No merge delle tre PR applicative**.

I riferimenti PR A6.1 restano nel ledger come fotografia storica; lo stato aggiornato è `a62` dentro [A6_ART_GALLERY_CROSS_AUDIT_2026-12-11.json](A6_ART_GALLERY_CROSS_AUDIT_2026-12-11.json). Nessuna nuova CAP o associazione.
