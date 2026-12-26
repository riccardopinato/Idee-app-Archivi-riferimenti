# Piano di integrazione Flutter — CAP-0065

**NON ESEGUITO — proposta da adattare all'app.**

1. Leggere Product Bible/roadmap e fissare commit SHA del repository destinatario.
2. Cercare componenti Golden e codice equivalente già presente: riuso prima di duplicazione.
3. Definire piccolo adattatore per **Routine wearable e battery optimization audit** sui modelli e servizi canonici, senza imporre nuovo stack o un secondo database.
4. Verificare licenze e impatto di SDK, modelli, storage, rete, permessi; local-first e consenso dove previsti.
5. Creare una UI coerente con il progetto, con preview, errore comprensibile e rollback dei dati.
6. Eseguire analyze, unit/widget test, build, dimensione APK e QA device se richiesto.

## Vincoli dal registro

Test OEM reale multi dispositivo e Doze

**Non dichiarare codice pronto o piattaforma supportata senza sorgente e test.**

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): Battery_Guard: 80% → 65%; FocuSense: 80% → 70%.
- Motivazione: Valore dei controlli energetici elevato ma dipendenza fisica multi-OEM, FocuSense solo dati sensori contestuali e Battery Guard HOLD; riconciliare Phone Guard separatamente. Non abbassare barriere fisiche.
- Evidenze: https://github.com/riccardopinato/FocuSense/blob/859542aec524a059a8df3dad6078874d65bfad96/app/src/main/java/com/utilitylab/focussense/domain/BestConditionsEngine.kt · https://github.com/riccardopinato/Battery_Guard/commit/ea92ff874210239c69417ec9e0f6a91673092f47
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
