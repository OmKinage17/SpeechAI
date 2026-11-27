> Repository audit: 12 November 2026. Evidence is the current working tree, including pre-existing uncommitted changes. **Implemented** means a source path exists; it does not establish successful execution or clinical validity. **Partial** means a material behavior is missing or provisional. **Planned** means documentation/proposal only. **NOT VERIFIED** means evidence is insufficient. No secrets or personal records were inspected or reproduced. All paths below are repository-relative.

# Security, privacy and deployment

## Source-based findings

| Area | Observed behavior | Implication / proposed improvement |
|---|---|---|
| Passwords | `main.py::hash_password` / `verify_password`: PBKDF2-HMAC-SHA256, random 16-byte salt represented as hex, 100,000 iterations, constant-time comparison | Hashing implemented; policy/rate limiting and current hardening suitability not assessed |
| Main tokens | `generate_token` / `verify_token`: identity:timestamp:signature, HMAC-SHA256, seven-day age check | Custom token, not JWT. Secret is hard-coded (value omitted); move/rotate through managed configuration; reject future timestamps and define revocation |
| Video identity | `router.py::get_user_id` takes first part of a three-part bearer string | Signature and age are not checked; identity spoofing possible by source inspection |
| Reports | Main/video report handlers accept path user identity when anonymous/invalid auth | Missing authorization; unpredictable IDs are not access control |
| Video polling | `get_session_status` checks no owner/authentication | Report data accessible if job ID obtained |
| Video delete | DB deletion uses parsed identity; cache is untouched | Spoofing undermines ownership; cache can retain deleted reports; active job may re-persist |
| Browser auth | Token/user in localStorage | Script-readable session data; XSS/session protections need review |
| CORS | Wildcard origins/methods/headers and credentials=True | Restrict production origins and verify browser behavior |
| Registration | Plain strings, duplicate query before insert | No typed email/password policy or unique index found |
| Upload limits | Video 100 MiB cap; audio no explicit cap | Add type/codec/duration constraints and process/request timeouts |
| Filename trust | Audio temp filename incorporates upload filename | Use server-generated filename and canonical path containment |
| Errors/logs | Exception text returned/logged; provider snippets and registration email can be logged | Redact and use safe errors/log retention |
| Model artifacts | Backend checkpoint loading allows Python objects | Load only trusted, hashed checkpoints; audit provenance |

This is a source audit, not an exploit or penetration test. No actual credential value, authentication token or user record is included.

## Privacy boundaries

Raw uploads, extracted audio and frames are deleted on normal processing success/failure via finally blocks. This is best-effort cleanup, not guaranteed erasure after crashes, pre-worker failures, browser retention, OS snapshots or backups. Transcripts, prompts, account details and behavior indicators persist in MongoDB; raw cleanup does not anonymize them.

External feedback may transmit transcripts/metrics; TTS transmits reference text. Browser Web Speech hosting/retention is NOT VERIFIED. The app is not established as entirely offline. No consent ledger, retention TTL, account erasure workflow, audit trail or verified encryption configuration was found. GDPR/HIPAA, medical-device status and clinical compliance are NOT VERIFIED; no compliance claim should be made. Participant collection needs appropriate ethics/consent review and a documented data-management protocol.

## Deployment evidence and gaps

The current arrangement is one FastAPI process including video routes, a React build and MongoDB. Historical plans for a separate video service on port 8001 are not implemented. `frontend/dist` exists but is generated and excluded; it does not prove hosting. No Dockerfile, Compose/Kubernetes definition, CI workflow, production proxy or deployment manifest was located in source inventory. Hosted URL, uptime, TLS and production resource capacity are NOT VERIFIED.

Configuration variables evidenced by code include `MONGODB_URI`, `GROQ_API_KEY`, `GEMINI_API_KEY`, `VITE_API_BASE_URL`, `VITE_VIDEO_API_URL`, and `ENABLE_EMOTION`. Values were not inspected. Frontend production defaults to same-origin; development defaults to backend port 8000. Video override is a complete route base, normally including `/video`. `ENABLE_EMOTION` is declared without an effective implemented emotion-model path. `MAX_DURATION_SEC=180` is declared but not enforced in router/worker. These are not working controls merely because constants exist.

Proposed deployment: HTTPS reverse proxy/frontend ? authenticated API with strict upload bounds ? bounded durable job workers ? indexed/backed-up MongoDB with retention and protected temporary/model storage. Add model/DB readiness, timeouts, retries, recovery, orphan cleanup and structured measurements. Current synchronous ASR/subprocess/vision operations inside async functions can block the event loop. In-memory dictionaries, cache-first reads and per-process singleton models prevent reliable scaling without redesign. CPU/GPU memory and throughput sizing remain experimental work.
