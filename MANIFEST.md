# KUZAI BACKUP SNAPSHOT

Status --> HISTORICAL SNAPSHOT / GENERATED 2026-05-24 / NOT A LIVE RUNTIME STATUS DOCUMENT

The current repository and operational documentation are maintained separately. Cross-project documentation review is performed through [MAJ-THEKUZNETWORK.md](MAJ-THEKUZNETWORK.md).

## BACKUP METADATA

Generated at --> 20260524-174850
Source path --> /var/www/html/KUZAI
Repository path --> /root/KUZAI-CHAT

## BACKUP CONTENT

- KUZAI PHP application
- public interface
- CSS / JS assets
- API endpoints
- application configuration
- logo assets
- SearXNG configuration when available
- SearXNG systemd service when available
- Piper voice JSON metadata when available

## EXCLUDED RUNTIME CONTENT

- generated TTS WAV files
- temporary TTS files
- uploaded user files
- conversation runtime files
- local backup files
- large Piper ONNX model file

## LARGE MODEL EXPECTED PATH

/opt/kuzai-tts/piper/models/en_US-lessac-high.onnx

## CURRENT APPLICATION PATH ON SERVER

/var/www/html/KUZAI

## CURRENT VALIDATED FEATURES

- local llama.cpp chat
- qwen3-8b-q5km model
- Piper TTS
- eSpeak fallback
- speech text cleanup before TTS generation
- WEB ON / WEB OFF
- VOICE ON / VOICE OFF
- upload support
- black KUZAI UI charter
- Anta typography
- integrated logo
- toolbar stabilized
- local SearXNG web search (Bing and Yandex only; STEP 08 FINAL)

**Operational reference (2026-12-19, STEP 08 FINAL):** SearXNG `2026.4.24+a7ac696b4` on `127.0.0.1:8888`, with Bing and Yandex only. Google and all other engines are disabled. Direct search tests passed 12/12; browser integration was operator-confirmed. Automated application HTTP validation was not confirmed. See the [final GOGIT report](https://github.com/Kusanagi8200/KUZAI-CHAT/blob/a29e5ff59b824b1591392a35fdc66147e9a72308/reports/assistant-results/latest.json).

The historical exported SearXNG configuration is not the validated production configuration and must not be deployed unchanged.

---

##### **`THE KUZ NETWORK - KUSANAGI8200 - @2026`**
