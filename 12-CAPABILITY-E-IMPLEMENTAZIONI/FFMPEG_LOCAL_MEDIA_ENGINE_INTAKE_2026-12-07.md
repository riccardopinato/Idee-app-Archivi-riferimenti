# FFmpeg — Shared Local Media Engine | Candidate intake

Date: 2026-12-07
Status: RESEARCH / E0 CANDIDATE — NOT ADMITTED AS CAP-NNNN
Family: Local Media Engine / deterministic processing (NOT Tiny AI)
Decision: catalog-only; NO code integration, NO certified donor, NO Golden, NO product approval
Factory baseline: riccardopinato/App-Factory-Core @ 814302aedbe1c2de8b7890b7a901ecb7211ef47e
Catalog base: riccardopinato/Idee-app-Archivi-riferimenti @ 11f15cc7cf3c2997dda6dcfd53ae038e4703cf6c

## Sources
- Upstream: https://ffmpeg.org/ and https://github.com/FFmpeg/FFmpeg
- Official documentation: https://ffmpeg.org/documentation.html
- ffprobe: https://ffmpeg.org/ffprobe.html
- Legal/license checklist: https://ffmpeg.org/legal.html
- Existing archive mention: 11-NUOVE-IDEE/IA-2026-11-02/EXTRA/EXTRA-05.md (Swap-Sound; FFmpeg named as technology only)
- Existing repo search 2026-12-07: no independent FFmpeg capability identified, but **not** a comprehensive CAP schema deduplication.

## Definition
FFmpeg is a multimedia processing toolkit, **not an AI model**. It supports transcoding, remuxing, trimming, filters, audio extraction and frame generation. ffprobe can inspect streams, codecs, bitrates, duration and other technical media metadata. It may preprocess media for on-device ML models; the ML inference itself is separate.

Proposed reusable functional interfaces, for *future* adapter design:
1. MediaInspector: validate selected URI/path and inspect streams with bounded resource use.
2. VideoProcessor: trim/remux/transcode with declared input/output formats.
3. AudioProcessor: extract/convert audio, resample for speech-model input.
4. PreviewGenerator: thumbnail/short preview generation on demand.
5. ProcessingJob: progress, cancellation, timeout, temp-file cleanup, atomic output and non-destructive failure.
6. AIMediaBridge: explicitly optional conversion/preprocessing before model inference.

## Suggested consumers (hypotheses; NOT integrated)
| Consumer | Potential task | Initial priority |
|---|---|---|
| FrameLab | frame extraction, encoding, GIF/export | P1 |
| Android Omni Cleaner | inspect media, optional user-approved compression; never overwrite originals | P1 |
| AppLab / Factory | local deterministic capture conversions and video QA artifacts | P1 |
| Notes-Ecosistema | audio extraction/preprocessing for optional transcription | P2 |
| Anna's Diary | optional video/audio attachment compression with sync/privacy safeguards | P2 |
| Infinite personal phone gallery | video preview thumbnails | P2 |
| Art Drift | optional slideshow/video export | P3 |

All product integrations require the respective Product Bible/roadmap authorization.

## Distribution and licensing gates
- Upstream FFmpeg defaults primarily to LGPL-2.1-or-later; particular optional features or dependencies can trigger GPL or other constraints. **Exact build configuration determines obligations**. Never assume a general-purpose binary is suitable for a closed-source commercial application.
- Pin an upstream full source SHA, inspect `configure` flags, linked codecs/dependencies and redistribution notices. Verify applicable LGPL/GPL obligations and patent/codec licensing independently.
- Audit Android/iOS availability, ABI packaging, hardware acceleration, supported versions and app store policies. Do not select an unmaintained Flutter wrapper by default.
- Android baseline: measure an ARM64 minimal build and its APK/AAB size impact against platform-native MediaCodec/MediaExtractor/Media3 alternatives; no claimed fixed binary size.
- Preserve local-first privacy; use scoped storage/SAF, explicit consent for destructive changes, constrained inputs and clear workdir/temp cleanup.

## Verification to promote E0 -> E1/E2/E3
1. Deduplicate against the canonical CAP registry and cross-app associations **before assigning an ID**. Regenerate canonical catalog views only when an actual CAP is admitted.
2. Pin upstream source SHA and enumerate target modules, architecture, toolchains and licenses; record source file paths.
3. Compare minimal FFmpeg vs native APIs using a reproducible fixture matrix (MP4/H.264/AAC, WebM/Opus, bad files, oversized inputs; test supported codec availability rather than assume it).
4. Implement a small isolated adapter with typed job results, progress/cancel/timeouts, safe output and structured errors.
5. Run exact-source CI tests on actual build configuration, size and performance benchmarks and failure-path tests. Do not conflate CI green with real-device proof.
6. Validate at least one approved consumer; E3 scoped donor requires test and CI/runtime evidence. E4 device/provider proof and E5 cross-app reuse remain distinct; Golden promotion requires further evidence.

## Decision
Keep this as a **research-only cross-app engine candidate**, not as a Tiny AI, not as a deployed cross-app dependency, and not as a Golden Rule. No runtime source, app settings, golden index, registry or canonical CAP counters changed by this dossier.
