# A6.3 — Collaudo fisico Art Drift / GalleryDrift

**12 dicembre 2026 — audit di preparazione, non certificazione dispositivo.** Matrice machine-readable: [48 test A6.3](A63_ART_GALLERY_PHYSICAL_QA_MATRIX_2026-12-12.json) (**32 Gallery**, **16 Art**; **48 NOT_RUN**). Gli esiti reali possono essere registrati solo dopo l'esecuzione sul telefono e la raccolta delle prove: la CI verde **non** converte `NOT_RUN` in `PASS`.

## Build e source pin verificati

| Build da provare | PR / commit sorgente | CI esatta | Output CI |
|---|---|---|---|
| Art Drift Android | [#136](https://github.com/riccardopinato/ArtDrift-Infinite-Art-Gallery/pull/136) · `081383362b0922bb9cb61b63f5f6d25e63bf0437` | [48800586680 — PASS](https://github.com/riccardopinato/ArtDrift-Infinite-Art-Gallery/actions/runs/48800586680) | `ArtDrift-Android-ARM64-internal-552689fa5c6f5cd25a4a6c19cfa6939719b0ee5b` (artifact 16528644652) |
| Art Drift Web | stesso #136 | [48800587002 — PASS](https://github.com/riccardopinato/ArtDrift-Infinite-Art-Gallery/actions/runs/48800587002) | Web preview artifact disponibile |
| Art editorial-only 100 Walters/6 lingue | stesso #136 | [48800586712 — PASS](https://github.com/riccardopinato/ArtDrift-Infinite-Art-Gallery/actions/runs/48800586712) | Report non pubblicante, nessuna certificazione di diritti |
| GalleryDrift Android | [#12](https://github.com/riccardopinato/GalleryDrift/pull/12) · `2152624cc0abd46e3137ec474dbd6169bdc3a33c` | [48800789622 — PASS](https://github.com/riccardopinato/GalleryDrift/actions/runs/48800789622) | `GalleryDrift-ARM64-internal-0984933ee8114a7b2016425ce5f25bdd6b9e976a` (artifact 16530137910) |
| Gallery Core opt-in upgrade candidate | [#30](https://github.com/riccardopinato/GalleryDrift/pull/30) · `76e851a9c62a1bd2c5fbb1aa84b17c08a918b300` | [48774957539 — PASS](https://github.com/riccardopinato/GalleryDrift/actions/runs/48774957539) | **Separato da #12**; pin `39104da...` non in Gallery main |

I nomi artifact includono l'identificativo checkout del workflow, non necessariamente lo SHA HEAD della PR. L'associazione **run → PR → head** è verificata dai metadati GitHub del workflow e documentata nel ledger.

Per Art #136 risultano PASS Android (test/package/analyze/APK), Web, Fast Track editoriale e museum-only non-deploy. Gallery #12 è PASS su analyze/test/ARM64, controllo ABI/dimensione e verifica **certificato di firma interna** (non firma Play). Le due PR e la #30 rimangono **Draft, nessun merge**, senza QA su telefono.

## Scaricamento e installazione senza rischiare dati esistenti

1. Aprire il link del workflow desiderato nella tabella → sezione **Artifacts** → scaricare lo ZIP contenente l'APK **ARM64 interno**; estrarre localmente il file APK. Questo documento non contiene foto personali né copie APK.
2. **Usare preferibilmente un dispositivo di prova o un profilo isolato**, con soli media sacrificabili. Non fare `adb uninstall`, non cancellare la galleria e **non** installare sopra una versione esistente con firma diversa.
3. Prima di ogni aggiornamento: verificare package ID, `versionCode` e SHA-256 del certificato con gli strumenti Android SDK (`apkanalyzer`/`apksigner`) e confrontarli con l'installazione presente. La firma di CI è per test interni e può non coincidere con la chiave stabile.
4. Su Windows PowerShell, con ADB installato, raccogliere solo diagnostiche prive di dati personali:

```powershell
adb devices
adb shell getprop ro.build.version.release
adb shell getprop ro.build.version.sdk
adb shell dumpsys meminfo com.riccardopinato.gallerydrift
adb shell dumpsys meminfo com.riccardopinato.artdrift
```

Per una sessione di test Android con firma verificata e profilo isolato si può usare `adb install <percorso.apk>`; `-r` è appropriato **soltanto** se l'identità di firma coincide e si vuole aggiornare quell'installazione. Non condividere log integrali contenenti URI/path privati, foto, nomi, account o token.

## Priorità dei test fisici

**Gallery — P0 prima di qualunque merge**: permessi negati/parziali/revocati; cartelle selezionate e dati non selezionati; oltre 800 e 5.060 media; viewer se un'altra app cancella/sposta file; 48MP/EXIF; consenso OS annullato/approvato, ripristino, cancellazione definitiva **solo su immagini fittizie**, batch parziali; default e disattivazione WorkManager; precision/recall su set annotato; backup valido/corrotto; traffico SDK e confini privacy.

**Art — P0 prima di qualunque merge che dichiari UX completa**: pan/pinch/fling, camera e culling, frame/memoria, anteprime offline, provenienza e diritti, Doppelgänger, distinzione tra runtime e pilota Walters; delta a singola lingua e a fingerprint cambiata. Per #136 i nuovi file sono solo workflow/adapter/test: lo scopo non è pubblicare nuove opere.

**Profili device minimi proposti**: Android 11–13 medio gamma; Android 14+ con accesso foto limitato; secondo OEM o SD se disponibile; profilo memoria/batteria vincolati. Dati di prova: mini-album con media sacrificabili, album 5.060+ (10.001 opzionale per stress), corpus di ricerca annotato (TP/FP/FN) e matrice documentata di fonti/diritti museo. Questi dataset **non risultano già creati**.

Ogni voce della [matrice JSON](A63_ART_GALLERY_PHYSICAL_QA_MATRIX_2026-12-12.json) definisce **ID, priorità, procedura, esito atteso, evidenza, dispositivo, hash APK e stato**. Stato iniziale `NOT_RUN` per tutte le 48 voci. Dopo prove reali, i valori ammessi sono `PASS`, `FAIL`, `BLOCKED`, `NOT_APPLICABLE`, mantenendo l'evidenza; qualsiasi fallimento P0 mantiene il merge in HOLD fino a fix e retest.

## Gate proprietario ancora aperto: indicizzazione automatica

In Gallery #12, `BackgroundIndexer.enabled() => getBool('gallerydrift.autotag.enabled') != false` rende il servizio **attivo di default** per cartelle scelte. La scelta fra opt-in disabilitato inizialmente o comportamento automatico con disclosure e consenso deve essere esplicita, verificabile in UI e sottoposta a QA. Il PASS della CI non è autorizzazione a cambiarlo o a rilasciarlo.

## Verdetto A6.3

**SOURCE_IMPLEMENTED / CI_GREEN** per i perimetri della PR #12 e #136 verificati; **PHYSICAL_ACCEPTED = NO, RIGHTS_APPROVED = NO, PLAY_READY = NO**. Non sono emerse regressioni nei check automatici; l'assenza di prove fisiche non dimostra l'assenza di bug. La [PR catalogo #206](https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/pull/206) è soltanto audit, non autorizza merge delle app.

**Prossimo gate:** eseguire sui device i test `G-01`…`G-32` e `A-01`…`A-16`, compilare evidenze senza media privati, prendere la decisione sul default WorkManager e riesaminare PR #12/#136 separatamente.
