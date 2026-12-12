# A6.4 — Privacy dell’indicizzazione automatica GalleryDrift

**12/12/2026 — perimetro GALLERY_ONLY.** Codice candidato nella [PR #12](https://github.com/riccardopinato/GalleryDrift/pull/12), ancora Draft e **non presente in main**. Core condiviso e Art Drift invariati. [Matrice fisica 48 casi](A63_ART_GALLERY_PHYSICAL_QA_MATRIX_2026-12-12.json), aggiornata solo in G-23 e G-24, rimane **48 NOT_RUN**.

## Correzione del blocco privacy

| Comportamento | Prima della modifica | Candidato A6.4 |
|---|---|---|
| Prima installazione, preferenza mancante o vecchio ON senza nuovo consenso | `getBool(...) != false`: analisi automatica **ON** | **OFF**, a meno che entrambi `gallerydrift.autotag.enabled=true` e `gallerydrift.autotag.consent.v1=true` siano presenti |
| Job preesistenti di migrazione, incluso vecchio true senza consenso versionato | Potenzialmente schedulati senza scelta | All'avvio `cancelByTag` quando consenso assente/revocato; dispatcher ricontrolla il consenso |
| Attivazione | Switch immediato | Conferma esplicita, **6 lingue**, solo dopo si salva `true` e si schedulano i job |
| Disattivazione | Memorizzata e cancel | Memorizza `false` **prima** di cancellare; controlli fail-closed e rollback su errore di scheduling |
| Ricerca “Analizza foto” | Schedulava WorkManager e non agiva senza flag automatico | Analisi **manuale in primo piano**, massimo 48 immagini per pressione, senza job periodici |
| Eliminazione etichette locali | Icona “Cancella indice” avviava in realtà retry | Azione reale di cancellazione indice con conferma; foto e video originali inalterati |
| Etichette già calcolate | Persistono | **Persistono anche dopo OFF** finché l'utente non sceglie “Cancella indice visivo” |

**Correttezza multi-isolate:** prima di schedulare/eseguire lavori automatici la preferenza viene riletta da storage (`SharedPreferences.reload()`), evitando di utilizzare un consenso obsoleto nei worker. Da verificare in Android reale durante una disattivazione con job attivo.

**Fonti e prova:** [indice/scheduling](https://github.com/riccardopinato/GalleryDrift/blob/fix/gd-01-10-catalog-media-reliability/lib/search/background_indexer.dart), [consenso impostazioni](https://github.com/riccardopinato/GalleryDrift/blob/fix/gd-01-10-catalog-media-reliability/lib/screens/album_settings.dart), [ricerca manuale e cancellazione](https://github.com/riccardopinato/GalleryDrift/blob/fix/gd-01-10-catalog-media-reliability/lib/main.dart), [6 localizzazioni](https://github.com/riccardopinato/GalleryDrift/blob/fix/gd-01-10-catalog-media-reliability/lib/localization.dart) e [test automatici](https://github.com/riccardopinato/GalleryDrift/blob/fix/gd-01-10-catalog-media-reliability/test/background_indexer_privacy_test.dart). L'APK test è interno, non Play-ready.

## Prove Android eseguibili senza dati personali

**Dispositivo consigliato:** Android con spazio/profilo separato e solo una cartella contenente foto sintetiche sacrificabili. Non sovrascrivere l'installazione firmata già presente: controllare package, versionCode e certificato. Usare l'APK esatto dell'[ultima CI della PR #12](https://github.com/riccardopinato/GalleryDrift/pull/12/checks), non un artefatto A6.3 obsoleto.

1. **G-23A — Fresh install:** aprire Impostazioni senza toccare l'interruttore. Deve essere OFF; nessun job automatico WorkManager. Selezionare una cartella e controllare che rimanga OFF.
2. **G-23B — Scansione manuale:** Cercare → Analizza foto, con interruttore OFF. Devono essere elaborate al massimo 48 immagini per invocazione senza iscrizione a job ricorrenti.
3. **G-23C — Consenso negativo e migrazione:** Impostazioni → switch ON → Annulla (o chiusura dialogo). Lo switch rimane OFF e non vengono creati job. Anche un vecchio `enabled=true` privo di `consent.v1=true` richiede un nuovo consenso.
4. **G-23D — Consenso positivo:** riprovare → confermare. Solo allora si può pianificare una scansione locale a piccoli lotti con vincoli batteria/storage.
5. **G-24A — Revoca:** switch OFF, terminare/riavviare app e telefono. Non devono ripartire job automatici; le etichette già generate devono rimanere consultabili finché non vengono cancellate.
6. **G-24B — Eliminazione indice:** Ricerca → Cancella indice visivo → Annulla (nessun effetto), poi Conferma (spariscono solo le etichette; immagini originali conservate).

Ripetere almeno il testo del consenso in **it/en/es/fr/de/pt** e testare diniego/revoca accesso foto, WorkManager in background, reboot, risparmio batteria e dataset **5.060+ media** secondo G-23/G-24/G-25/G-27/G-32 della matrice. Raccogliere solo screenshot di fixture e log puliti di dati personali. Eseguire ripristino/eliminazione definitiva del cestino **solo su immagini sacrificabili**.

## Gate residui

- **CI**: Flutter analyze/test, widget di consenso e APK Android exact-head; riportare il run effettivo, non il precedente `48800789622`.
- **Test dispositivo**: tutti **NOT_RUN**; Android WorkManager, permessi, runtime SDK, gestione spegnimento e latenza non vengono certificati da test Flutter su host.
- **Sicurezza**: il codice app non invia intenzionalmente foto a un server, ma le raccolte tecniche di SDK terzi e il modulo Data Safety del Play Store richiedono verifica e informativa pubblica approvata.
- **Mantenere Draft** PR #12 e PR #30; nessuna ammissione di release o cambio nei **199 CAP/441 associazioni** canonici.

**Prossimo gate:** validare la nuova CI del ramo, poi eseguire le sei prove sopra su Android reale e registrare esiti/E5 con screenshot e modello dispositivo, senza foto private.
