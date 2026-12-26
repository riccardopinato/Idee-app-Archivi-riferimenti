# CAP-0114 — compatibility plan for Notes/Anna/PDF

Notes at `3fd9b0df5ab3b7470c65721b4bad7f3fd8c59e6c` stores notes/media via `lib/src/domain/attachments.dart` and PDF annotations in `lib/src/domain/documents.dart`. Reuse these, keeping original data immutable; only preview a new text export after explicit selection. No automatic share.

To achieve production privacy: verify all required PII types and PDF raster/text/metadata, add robust and reversible-prevention tests, fail closed when unsupported, consider vetted SDK only after explicit commercial license clearance and native Android/iOS smoke. Do NOT reuse demo code with ambiguous licensing. Flutter package integration not attempted.

## Rivalutazione 2026-12-26

- Facilità stimata (non misura né probabilità): PDF-Unifier: 40% → 35%.
- Motivazione: PDF Unifier ora ha estrazione testo con permessi e output verificato ma oscuramento effettivo non coincide con overlay. Alto rischio recuperabilità PII, niente promozione. Notes HOLD; Anna copie privacy solo dopo scope legale.
- Evidenze: https://github.com/riccardopinato/PDF-Unifier/blob/4e070adcc8c72bd681c6090cd577755e09d3233a/app/src/main/java/com/example/PdfTextExtraction.kt · https://github.com/riccardopinato/PDF-Unifier/blob/4e070adcc8c72bd681c6090cd577755e09d3233a/app/src/main/java/com/example/PdfOutputStore.kt · https://github.com/riccardopinato/PDF-Unifier/actions/runs/51935070308 · https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/blob/d60c2e37b051bbb0846f0e438d937ff99a850de1/12-CAPABILITY-E-IMPLEMENTAZIONI/REGISTRO_CAPABILITY/CAP-0114.md
- Nessuna modifica alle roadmap, ai gate o ai diritti di riuso.
