#### **`KUZAI - THE LOCAL AI`**

[![GITHUB](https://img.shields.io/badge/GITHUB-555555?style=flat-square&logo=github&logoColor=white)](https://github.com/Kusanagi8200/KUZAI-CHAT)&#8202;![KUZAI-CHAT](https://img.shields.io/badge/KUZAI--CHAT-FFFFFF?style=flat-square)&#8202;![LINUX](https://img.shields.io/badge/LINUX-2EA043?style=flat-square)&#8202;![APACHE2](https://img.shields.io/badge/APACHE2-2EA043?style=flat-square)&#8202;![PHP](https://img.shields.io/badge/PHP-2EA043?style=flat-square)&#8202;![EXTENSA](https://img.shields.io/badge/EXTENSA-v0.8.2-2EA043?style=flat-square)&#8202;![QWEN4-35B-A3B](https://img.shields.io/badge/QWEN4--35B--A3B-NVFP4-2EA043?style=flat-square)&#8202;![SEARXNG](https://img.shields.io/badge/SEARXNG-2EA043?style=flat-square)&#8202;![PIPER TTS](https://img.shields.io/badge/PIPER%20TTS-555555?style=flat-square)&#8202;![1.0.0-beta.1](https://img.shields.io/badge/1.0.0--beta.1-D73A49?style=flat-square)
[![STATUS --> 1.0.0-beta.1](https://img.shields.io/badge/STATUS-1.0.0--beta.1-7bf2ff?style=flat-square)](#project-information)
[![DEPLOYMENT --> LOCAL, SELF-HOSTED, MODULAR](https://img.shields.io/badge/DEPLOYMENT-LOCAL%20%7C%20SELF--HOSTED%20%7C%20MODULAR-8fc4ff?style=flat-square)](#project-information)
[![RUNTIME --> EXTENSA](https://img.shields.io/badge/RUNTIME-EXTENSA-c19cff?style=flat-square)](#deployment)
[![PLATFORM --> LINUX](https://img.shields.io/badge/PLATFORM-LINUX-fbfdff?style=flat-square&logo=linux&logoColor=000000)](#deployment)


---

#### **`PRIVATE, SELF-HOSTED LOCAL AI ASSISTANT`**

KUZAI-CHAT is the browser-based local AI application of THE KUZ NETWORK. It uses the shared KUZ-TENSA inference service with Extensa v0.8.2, Qwen4-35B-A3B NVFP4, DFlash2 and INT8 KV cache. It combines streaming chat, file analysis, SearXNG search, Piper voice synthesis, configurable assistant profiles and Git-RAG workflows under local operator control.

<p align="center">
  <img src="./%20KUZAI-CHAT.png" alt="KUZAI-CHAT - local AI application interface" width="100%">
</p>



![KUZAI LLM3](https://github.com/Kusanagi8200/Kusanagi8200/blob/main/KUZAI-LLM3.png)


**Release version -->** `1.0.0-beta.1`  
**Header label -->** `A KUZ NETWORK SOLUTION - BETA 1.0.0`.


---

#### **`WHITE PAPER`**


> #### **`LOCAL AI IS NOT JUST ABOUT RUNNING A MODEL. IT IS ABOUT OWNING THE FULL STACK.`**

**KUZAI AI is a self-hosted local artificial intelligence control layer designed to keep models, prompts, files, repositories, voice generation, search workflows, and runtime services under the direct control of the operator.**

---

<a id="contents"></a>

#### **`TABLE OF CONTENTS`**

Select a section to expand or collapse its contents. All sections are closed by default.

<details>
<summary><strong><code>CURRENT DEVELOPMENT STATUS</code></strong></summary>

---

#### **`CURRENT DEVELOPMENT STATUS`**

**CURRENT INFERENCE ARCHITECTURE (2026-12-25).** Extensa v0.8.2 and Qwen4-35B-A3B NVFP4 are the active inference stack, with 16,384-token production context, native reasoning control and a generation meter. REST and SSE are qualified at engine level. Git-RAG embedding compatibility remains a separate qualification scope. See [shared inference architecture](INFERENCE-ARCHITECTURE.md).

**HISTORICAL STEP 08 - CLOSED / PASS (2026-12-19).** Production web search operational with Bing and Yandex. Project paused; release remains `1.0.0-beta.1`. The Qwen3-8B reference is the committed application configuration, not a fresh FHC2 runtime observation. On 2026-12-23, the FHC2 llama.cpp API at port 8080 reported `qwen3.5-9b-q4km` (8,953,803,264 parameters). This confirms the served model, not the application configuration or end-to-end chat routing. No application configuration was changed.

[Development history and validation reports](#development-history)



</details>

<a id="project-information"></a>

<details>
<summary><strong><code>PROJECT INFORMATION</code></strong></summary>

---

#### **`PROJECT INFORMATION`**

| Field | Value |
|---|---|
| **PROJECT** | KUZAI AI |
| **ECOSYSTEM** | KUZ NETWORK |
| **STATUS** | 1.0.0-beta.1 |
| **DEPLOYMENT** | LOCAL / SELF-HOSTED / MODULAR |
| **INFERENCE** | EXTENSA v0.8.2 / QWEN4-35B-A3B NVFP4 |
| **WEB SEARCH** | LOCAL SEARXNG SERVICE |
| **VOICE** | PIPER TTS / ESPEAK FALLBACK |
| **DIRECTION** | OPEN SOURCE / PRIVATE RUNTIME |


</details>

<a id="executive-summary"></a>

<details>
<summary><strong><code>1. EXECUTIVE SUMMARY</code></strong></summary>

---

#### **`1. EXECUTIVE SUMMARY`**

KUZAI AI is a local AI application and control layer that connects a browser interface to locally operated language models and supporting services.

The project does not define local AI as a model running behind a basic chat interface. It treats local AI as a complete technical chain including inference, prompt control, file processing, web-assisted research, voice synthesis, repository retrieval, storage, runtime supervision, and user controls.

The system is designed around open, auditable, reproducible, and replaceable components. Its current architecture combines Linux, Apache2, PHP, JavaScript, Extensa, SearXNG, Piper TTS, eSpeak NG, local storage, Git, and systemd-managed services.

KUZAI AI is intended for developers, technical operators, researchers, small organizations, private infrastructures, and users who require greater control over their AI environment.


</details>

<a id="project-position"></a>

<details>
<summary><strong><code>2. PROJECT POSITION</code></strong></summary>

---

#### **`2. PROJECT POSITION`**

Most commercial AI services centralize the model, application logic, pricing, data flow, feature set, and infrastructure inside an external platform.

Running inference locally removes part of that dependency, but inference alone does not create a complete usable AI system. A practical local platform also requires an interface, file ingestion, search, speech, retrieval, prompt management, storage, service monitoring, and operational controls.

KUZAI AI provides this application layer while preserving the ability to replace individual components as the local AI ecosystem evolves.

> **The operator must remain in control of the model, the prompt, the files, the runtime, the services, and the evolution of the system.**


</details>

<a id="objectives"></a>

<details>
<summary><strong><code>3. CORE OBJECTIVES</code></strong></summary>

---

#### **`3. CORE OBJECTIVES`**

- Run language-model inference on infrastructure controlled by the operator.
- Keep prompts, uploaded files, repository content, profiles, and generated data inside the local environment whenever possible.
- Use modular components that can be replaced without rebuilding the complete application.
- Expose system behavior through conventional source code, APIs, configuration files, services, and logs.
- Avoid mandatory dependence on a single cloud provider, model vendor, API, or subscription.
- Allow the platform to evolve progressively through optional modules.
- Support reproducible deployments and transparent infrastructure management.


</details>

<a id="architecture"></a>

<details>
<summary><strong><code>4. SYSTEM ARCHITECTURE</code></strong></summary>

---

#### **`4. SYSTEM ARCHITECTURE`**

KUZAI AI uses a browser-based frontend, a PHP application layer, and a local OpenAI-compatible inference endpoint provided by Extensa.

Optional services extend the local model with web results, uploaded documents, repository context, local speech generation, vector embeddings, repository editing, and controlled Git operations.

The validated Git-RAG architecture separates the PHP integration layer from a dedicated local Python service bound to loopback. Repository data, vector indexes, backups, and Git credentials remain inside the operator-controlled infrastructure.

```text
+--------------------------------------------------------------------------------------------------+
| USER / BROWSER                                                                                   |
+--------------------------------------------------------------------------------------------------+
                                                |
                                                v
+--------------------------------------------------------------------------------------------------+
| KUZAI WEB INTERFACE - HTML / CSS / JAVASCRIPT                                                    |
+--------------------------------------------------------------------------------------------------+
                                                |
                                                v
+--------------------------------------------------------------------------------------------------+
| APACHE2 / PHP API LAYER                                                                          |
+--------------------------------------------------------------------------------------------------+
        |                        |                        |                        |
        v                        v                        v                        v
+----------------------+ +----------------------+ +----------------------+ +----------------------+
| EXTENSA INFERENCE    | | FILE PROCESSING      | | SEARXNG WEB SEARCH   | | PIPER / ESPEAK       |
| 127.0.0.1:8080       | | LOCAL STORAGE        | | SOURCE CONTEXT       | | LOCAL AUDIO OUTPUT    |
+----------------------+ +----------------------+ +----------------------+ +----------------------+
                                                |
                                                v
+--------------------------------------------------------------------------------------------------+
| GIT-RAG PHP API                                                                                  |
+--------------------------------------------------------------------------------------------------+
                                                |
                                                v
+--------------------------------------------------------------------------------------------------+
| LOCAL PYTHON SERVICE - 127.0.0.1:8890                                                            |
+--------------------------------------------------------------------------------------------------+
                     |                                                    |
                     v                                                    v
+----------------------------------------------+     +----------------------------------------------+
| EMBEDDINGS (QUALIFICATION PENDING)          |     | LOCAL GIT REPOSITORIES                       |
| LOCAL VECTOR INDEX                           |     | READ / EDIT / BACKUP                         |
| RELEVANT SOURCE CHUNKS                       |     | STATUS / DIFF / COMMIT                       |
|                                              |     | PUSH / PULL --FF-ONLY / REINDEX              |
+----------------------------------------------+     +----------------------------------------------+
                     |
                     v
+--------------------------------------------------------------------------------------------------+
| CHAT CONTEXT INJECTION -> LOCAL EXTENSA INFERENCE -> TEXT RESPONSE -> BROWSER / LOCAL TTS      |
+--------------------------------------------------------------------------------------------------+
```


</details>

<a id="capabilities"></a>

<details>
<summary><strong><code>5. CORE CAPABILITIES</code></strong></summary>

---

#### **`5. CORE CAPABILITIES`**

- **LOCAL AI CHAT** - Browser-based conversation with locally generated responses, conversation context, generation interruption, session clearing, dynamic response rendering, and direct access to the shared local Extensa runtime.
- **LOCAL MODEL RUNTIME** - OpenAI-compatible local inference through Extensa with Qwen4-35B-A3B NVFP4, DFlash2 and INT8 KV cache.
- **FILE UPLOAD AND ANALYSIS** - Server-side upload, validation, textual extraction, local storage, and prompt-context injection for source code, logs, JSON, CSV, configuration files, scripts, markup, and technical documents.
- **LOCAL WEB SEARCH** - Locally hosted SearXNG search with result filtering, source URL extraction, contextual prompt injection, and an explicit WEB OFF or WEB ON operating mode.
- **SOURCE-AWARE ANSWERS** - Selected web results are transformed into structured model context so that locally generated answers can retain and display the original source URLs.
- **LOCAL VOICE SYNTHESIS** - Piper neural text-to-speech with browser playback, manual SPEAK controls, VOICE OFF or VOICE ON automatic playback, local WAV generation, and eSpeak NG fallback.
- **SPEECH TEXT CLEANING** - Displayed technical answers remain complete while URLs, source lists, code blocks, commands, paths, and other technical noise are removed from the spoken version.
- **CUSTOM LLM PROFILES** - Dedicated profile manager and profile editor with creation, runtime activation, direct editing, protected deletion, session locking, editable JSON configuration, JSON validation, server-side storage, SAVE / SAVE AND RUN workflows, and direct session-level application of specialized assistant behavior.
- **CUSTOM SYSTEM PROMPT** - Direct control over assistant identity, language, formatting, technical depth, task boundaries, priorities, response style, and domain-specific behavior.
- **GIT-RAG** - Optional local repository retrieval and controlled Git workspace operations including repository selection, file reading, editing with backup, status, diff, commit, push, fast-forward-only pull, reindexing, and chat-context injection.
- **RUNTIME STATUS** - Application, model, endpoint, service, repository, and health information exposed through local APIs, systemd supervision, logs, and standard Linux diagnostic tools.
- **LOCAL STORAGE** - Uploaded files, profiles, generated voice files, repository metadata, indexes, backups, and application state remain on operator-controlled storage.


</details>

<a id="local-chat"></a>

<details>
<summary><strong><code>6. LOCAL CHAT AND MODEL CONTROL</code></strong></summary>

---

#### **`6. LOCAL CHAT AND MODEL CONTROL`**

The chat API assembles the system prompt, conversation history, user input, uploaded file context, web results, active profile data, and optional repository context before sending the request to the local model.

The use of an OpenAI-compatible API reduces coupling between the interface and the model runtime. The operator can replace the active model without redesigning the browser application, provided the selected runtime remains compatible.

Model selection can therefore be based on available VRAM, system RAM, CPU performance, target language, coding ability, reasoning quality, context length, quantization level, and licensing.

- SEND starts a local generation request.
- STOP interrupts the active browser request.
- CLEAR resets the visible conversation state.
- Conversation context can be limited to control prompt size.
- Runtime parameters can be adjusted independently of the interface.
- The model endpoint can remain bound to loopback or a private network.


</details>

<a id="file-analysis"></a>

<details>
<summary><strong><code>7. FILE UPLOAD AND ANALYSIS</code></strong></summary>

---

#### **`7. FILE UPLOAD AND ANALYSIS`**

The upload module validates each file, checks its size and extension, extracts supported textual content, normalizes the result, applies configured length limits, and stores local metadata.

The uploaded content is then referenced by the chat request and injected as user-provided context.

This enables technical analysis without transferring the source document to a remote inference provider.

- Source-code review and debugging.
- Linux and application log analysis.
- Configuration and service-file inspection.
- JSON, YAML, XML, CSV, and structured-text examination.
- Shell-script and automation review.
- Technical-document summarization.
- Incident and troubleshooting context injection.


</details>

<a id="web-search"></a>

<details>
<summary><strong><code>8. WEB SEARCH AND SOURCE CONTEXT</code></strong></summary>

---

#### **`8. WEB SEARCH AND SOURCE CONTEXT`**

A local language model cannot independently retrieve current information. KUZAI AI uses a locally hosted SearXNG instance to provide controlled web-assisted research.

The search API receives the query, requests results from SearXNG, extracts titles, URLs, summaries, and engine information, then makes the selected results available as optional model context.

WEB OFF keeps the request inside local model knowledge, uploaded files, active profiles, conversation history, and any other locally selected context.

WEB ON automatically performs web search before final generation, displays the selected sources, and injects their context into the request sent to Extensa.

Search traffic may reach external search engines, but final answer generation remains local.

**VALIDATED WEB SEARCH CONFIGURATION - 2026-12-19**

- Production SearXNG version: `2026.4.24+a7ac696b4`.
- Active search engines: Bing and Yandex only.
- Google and other engines are disabled.
- Production endpoint remains `127.0.0.1:8888`.
- Individual, combined and default search validation: 12/12 PASS.
- Browser-based web search and local model source integration confirmed by operator testing.
- Experimental SearXNG upgrade archived and retired.
- Repository-to-web deployment comparison: 27/27 public files identical.
- Existing deployment synchronization mechanism retained.
- Source relevance and entity disambiguation remain areas for improvement.
- Independent browser engine and local web indexing are deferred.
- Automated application HTTP validation was not confirmed; see the [final GOGIT report](https://github.com/Kusanagi8200/KUZAI-CHAT/blob/a29e5ff59b824b1591392a35fdc66147e9a72308/reports/assistant-results/latest.json).


- Explicit WEB OFF and WEB ON mode.
- Automatic search before generation when WEB ON is active.
- Locally hosted SearXNG integration.
- Result title, URL, excerpt, and engine extraction.
- Controlled result limits.
- Source URL preservation.
- Prompt-context injection.
- Local fallback when automatic web search fails.
- Final inference through the local Extensa runtime.


</details>

<a id="voice"></a>

<details>
<summary><strong><code>9. LOCAL VOICE SYNTHESIS</code></strong></summary>

---

#### **`9. LOCAL VOICE SYNTHESIS`**

KUZAI AI includes a local speech pipeline that converts assistant responses into WAV audio without using a remote text-to-speech provider.

Piper is the primary neural TTS engine. The validated reference voice is en_US-lessac-high. eSpeak NG remains available as a local fallback when Piper cannot generate a valid audio file.

The browser can request speech manually through SPEAK controls or play assistant answers automatically when VOICE ON is enabled.

Displayed answers remain complete, while the spoken version is cleaned to remove code blocks, URLs, source lists, commands, paths, and other technical content that should not be read aloud.

- Manual SPEAK control for assistant responses.
- VOICE OFF and VOICE ON automatic playback modes.
- STOP AUDIO playback control.
- Local WAV generation and browser delivery.
- Piper en_US-lessac-high reference voice.
- eSpeak NG en-us+f4 fallback voice.
- Unique audio identifiers.
- Temporary audio-file cleanup.
- Speech-specific text normalization.
- Removal of URLs, source lists, commands, paths, code blocks, and technical noise.
- Local browser-state persistence for voice mode.


</details>

<a id="profiles"></a>

<details>
<summary><strong><code>10. CUSTOM PROFILES AND SYSTEM PROMPTS</code></strong></summary>

---

#### **`10. CUSTOM PROFILES AND SYSTEM PROMPTS`**

Custom profiles provide task-specific model behavior without modifying or retraining the model weights.

KUZAI now separates profile management from profile editing through two dedicated interfaces.

**PROFILE MANAGER**

- Dedicated `profiles.php` profile management interface.
- Create new profiles.
- Run an existing profile for the current KUZAI session.
- Edit an existing profile through the dedicated editor.
- Delete user profiles.
- Protected default profile.
- Active-profile and session-lock protection.
- Direct navigation between profile management, editing, and the main chat.

**PROFILE EDITOR**

- Dedicated `personality.php` editor.
- Blank creation mode for new profiles.
- Existing-profile loading through `?profile=<id>`.
- Structured form covering identity, scope, personality, tone, technical behavior, general behavior, safety, web/files, and voice configuration.
- Automatic JSON generation from the structured form.
- Editable JSON representation of the complete profile.
- JSON syntax validation before save.
- Invalid JSON blocks the save operation and produces an explicit error.
- Direct `SAVE THE MODIFIED JSON` operation.
- `SAVE PROFILE` workflow.
- `SAVE AND RUN PROFILE` workflow.
- `CLEAR EDITION` without deleting the stored profile.
- Server-side profile storage.
- Session-level profile activation.
- Runtime system-prompt injection.

The JSON editor provides an advanced mode for operators who want to modify the profile document directly instead of using only the structured form.


</details>

<a id="git-rag"></a>

<details>
<summary><strong><code>11. GIT-RAG REPOSITORY ANALYSIS</code></strong></summary>

---

#### **`11. GIT-RAG REPOSITORY ANALYSIS`**

Git-RAG is an optional local retrieval and repository workspace module designed to connect the assistant to source repositories cloned on controlled infrastructure.

The service exposes repository selection, active branch information, readiness status, file inventory, file sizes, text or binary classification, file reading, controlled editing, and timestamped backups before modification.

Repository content is indexed locally for retrieval and chat context injection. The historical llama.cpp embedding endpoint is not assumed compatible with Extensa; embedding integration requires separate qualification.

Validated Git operations include status, diff, commit, push, fast-forward-only pull, and explicit reindexing. Write operations remain deliberate and separate from ordinary chat requests.

Git-RAG runs as an independent local microservice. The main KUZAI AI application remains operational when the repository service is disabled or unavailable.

- Whitelisted public and private local repositories.
- SSH-based repository access under operator-controlled credentials.
- Single active repository workspace.
- Active branch and repository readiness information.
- Code, Markdown, text, JSON, YAML, configuration, and log indexing.
- Local embedding generation (backend compatibility requires separate qualification).
- Repository context injection into chat requests.
- Independent local service on 127.0.0.1 --> 8890.
- Dedicated standalone GIT-RAG repository management interface.
- Direct repository list on entry.
- Persistent active-repository selection using local browser state.
- Explicit BACK TO REPOS LIST and DESELECT REPO operations.
- Integrated repository file explorer with path, extension, size, and text/binary classification.
- Integrated file viewer and editor with EDIT, SAVE, and CANCEL controls.
- Explicit confirmation before repository file writes.
- Server-side timestamped backup before file modification.
- Backup path returned after successful file save.
- Repository dashboard showing file count, active branch, total indexed file size, index status, and Git status.
- Git status and diff inspection directly from the interface.
- Git operation results displayed directly in the repository interface.
- Explicit confirmation before PULL and PUSH operations.
- Operator-defined commit message before COMMIT.
- Fast-forward-only PULL operations.
- Manual repository reindexing.
- Reindex progress and results including chunk count, skipped chunks, and indexing duration.


</details>

<a id="runtime"></a>

<details>
<summary><strong><code>12. RUNTIME STATUS AND SERVICE SUPERVISION</code></strong></summary>

---

#### **`12. RUNTIME STATUS AND SERVICE SUPERVISION`**

KUZAI AI exposes local status information for the application, configured model, active model, inference endpoint, web-search service, Git-RAG service, PHP runtime, voice pipeline, and supporting infrastructure.

The runtime interface is primarily a supervision and diagnostic layer. It does not imply unrestricted remote administration of the host.

systemd provides startup management, dependency handling, automatic restart, service status inspection, and journal-based diagnostics.

- Extensa health, endpoint, and active-model checks.
- Inference service verification on 127.0.0.1 --> 8080.
- SearXNG verification on 127.0.0.1 --> 8888.
- Git-RAG verification on 127.0.0.1 --> 8890.
- Piper and eSpeak NG TTS validation.
- PHP syntax checking.
- Apache configuration testing.
- HTTP endpoint and JSON response testing.
- systemd unit status inspection.
- journalctl service-log inspection.
- Application version and environment information.
- Repository readiness and indexing status.


</details>

<a id="data-flow"></a>

<details>
<summary><strong><code>13. COMPLETE REQUEST DATA FLOW</code></strong></summary>

---

#### **`13. COMPLETE REQUEST DATA FLOW`**

Each optional context source is added only when it is selected, available, and relevant to the active request.

This layered structure keeps the request path visible and allows each module to be tested independently.

```text
BASE SYSTEM PROMPT
        +
ACTIVE CUSTOM PROFILE
        +
CONVERSATION HISTORY
        +
USER PROMPT
        +
UPLOADED FILE CONTEXT
        +
WEB SEARCH CONTEXT
        +
GIT-RAG REPOSITORY CONTEXT
        |
        v
LOCAL EXTENSA INFERENCE
        |
        v
TEXT RESPONSE
        |
        +-------------------------+
        |                         |
        v                         v
BROWSER DISPLAY          LOCAL TTS GENERATION
```


</details>

<a id="privacy"></a>

<details>
<summary><strong><code>14. PRIVACY AND SECURITY MODEL</code></strong></summary>

---

#### **`14. PRIVACY AND SECURITY MODEL`**

Local inference reduces the need to transmit prompts, documents, source code, repository context, and private operational data to an external AI API.

Local deployment does not automatically guarantee security. The operator remains responsible for operating-system hardening, authentication, network exposure, firewall rules, filesystem permissions, repository credentials, backups, logs, software updates, and model licensing.

External traffic can still occur when web search is enabled, repositories are pulled or pushed, packages are installed, or models are downloaded.

Git-RAG write operations require particular attention because an edit, commit, push, or synchronization operation can modify a working tree or remote repository.

- Bind internal model, search, and Git-RAG endpoints to loopback or a trusted private network.
- Protect public access with authentication, TLS, and appropriate reverse-proxy rules.
- Use an explicit repository whitelist.
- Run repository operations under a dedicated service account where possible.
- Apply least-privilege filesystem and SSH permissions.
- Protect private keys, access tokens, and repository credentials.
- Require explicit operator actions for edit, commit, push, and pull operations.
- Create timestamped backups before modifying repository files.
- Use fast-forward-only pulls to avoid implicit merge operations.
- Review status and diff output before commit or push.
- Separate public presentation services from private AI runtime services.
- Review application logs, service journals, and repository activity.
- Apply controlled backup, retention, and restoration policies.
- Validate every optional external integration.


</details>

<a id="deployment"></a>

<details>
<summary><strong><code>15. DEPLOYMENT STACK</code></strong></summary>

---

#### **`15. DEPLOYMENT STACK`**

The application can run on a workstation, development computer, dedicated GPU host, private LAN server, or small organizational infrastructure.

The reference deployment uses Ubuntu, Apache, PHP, Extensa, SearXNG, Piper, Git, and an independent local Git-RAG service.

Performance depends on the selected model, context size, quantization, CPU, RAM, GPU, VRAM, storage, embedding workload, and runtime parameters.

The listed model and endpoints describe the validated reference installation. Components remain replaceable.

```text
OPERATING SYSTEM     UBUNTU 24.04 LTS / LINUX
WEB SERVER           APACHE2
BACKEND              PHP 8.4
FRONTEND             HTML / CSS / JAVASCRIPT
LLM RUNTIME          EXTENSA v0.8.2 OPENAI-COMPATIBLE API
REFERENCE MODEL      QWEN4-35B-A3B NVFP4
MODEL FORMAT         NVFP4
INFERENCE ENDPOINT   127.0.0.1:8087
EMBEDDINGS           SEPARATE QUALIFICATION REQUIRED
WEB SEARCH           SEARXNG
SEARCH ENDPOINT      127.0.0.1:8888
GIT-RAG SERVICE      LOCAL PYTHON MICROSERVICE
GIT-RAG ENDPOINT     127.0.0.1:8890
VOICE ENGINE         PIPER TTS
REFERENCE VOICE      EN_US-LESSAC-HIGH
VOICE FALLBACK       ESPEAK NG
SERVICE CONTROL      SYSTEMD
LOCAL STORAGE        FILESYSTEM
REPOSITORY LAYER     GIT + LOCAL INDEXES + BACKUPS
```


</details>

<a id="use-cases"></a>

<details>
<summary><strong><code>16. USE CASES</code></strong></summary>

---

#### **`16. USE CASES`**

- Private technical assistance.
- Linux, server, and network troubleshooting.
- Source-code review and debugging.
- Local analysis of internal documents.
- Repository exploration and software architecture review.
- Web-assisted research with source context.
- Task-specific assistants using custom profiles.
- Voice access to locally generated answers.
- Local AI infrastructure experimentation.
- Evaluation of open-weight language models.
- Controlled development of retrieval and agentic workflows.


</details>

<a id="limitations"></a>

<details>
<summary><strong><code>17. CURRENT LIMITATIONS</code></strong></summary>

---

#### **`17. CURRENT LIMITATIONS`**

KUZAI AI is an evolving beta project. Owning the stack also means owning its validation, operation, security, maintenance, permissions, backups, and technical debt.

- Inference performance remains constrained by local hardware.
- Response quality depends on the selected model, context size, prompt structure, and quantization.
- The current upload pipeline is primarily designed for text-compatible formats.
- Web sources do not eliminate hallucinations, outdated information, or interpretation errors.
- Git-RAG quality depends on index freshness, embeddings, chunking, retrieval strategy, and source selection.
- The current Git-RAG workflow is centered on one active repository context.
- Multi-branch comparison and combined multi-repository retrieval remain limited.
- Repository write operations require appropriate permissions, review, backups, and operator discipline.
- The base installation does not provide universal multi-user isolation.
- Authentication and hardening depend on the deployment environment.
- The platform requires active Linux system administration and maintenance.
- Feature parity with large commercial AI platforms is not guaranteed.


</details>

<a id="development-history"></a>

<details>
<summary><strong><code>DEVELOPMENT HISTORY - STEP 08</code></strong></summary>

---

#### **`DEVELOPMENT HISTORY - STEP 08`**

**2026-12-19 - Web search reliability, engine selection and production validation**

| Step | Development / validation | Result |
|---|---|---|
| 08C | Initial SearXNG audit; default search returned no results | FAIL |
| 08D | Benchmark of 47 search engines; 14 returned results | PASS |
| 08E | Google regression diagnostics | PASS |
| 08F | Upstream Google engine implementation review | PASS |
| 08G | Production preflight and full SHA-256 verified backup | PASS |
| 08G | Parallel SearXNG installation and isolated configuration | PASS |
| 08G | Isolated Google search test; access denied; Bing remained functional | FAIL |
| 08H | Network and access-denial diagnostics | PASS |
| 08I | Retire and archive experimental installation | PASS |
| 08I | Back up configuration and enable Bing and Yandex exclusively | PASS |
| 08I | Restart and validate production: 12/12 search tests | PASS |
| 08I | PHP integration audit and syntax validation | PASS |
| 08I | Apache HTTP preflight | PASS |
| 08I | Repository/deployment audit: 27/27 identical public files | PASS |
| 08I | Existing synchronization mechanism audit | PASS |
| 08 FINAL | Final GOGIT report and operator browser validation | PASS |

**Final operational state:** Original SearXNG version `2026.4.24+a7ac696b4` retained; Bing and Yandex enabled; Google and other engines disabled. Experimental upgrade archived. No application code changes were required for this search configuration.

**Validation limits:** Automated application HTTP validation was not confirmed. Source relevance and entity disambiguation remain improvement areas. Browser-based retrieval and local web indexing are deferred. The project is paused; no next development step has been started.

**Evidence:** [STEP 08 historical reports](https://github.com/Kusanagi8200/KUZAI-CHAT/tree/a29e5ff59b824b1591392a35fdc66147e9a72308/reports/assistant-results/history) · [FINAL GOGIT report](https://github.com/Kusanagi8200/KUZAI-CHAT/blob/a29e5ff59b824b1591392a35fdc66147e9a72308/reports/assistant-results/latest.json) · [Technical installation guide](KUZAI-INSTALL-DEV.md).


</details>

<a id="roadmap"></a>

<details>
<summary><strong><code>18. DEVELOPMENT ROADMAP</code></strong></summary>

---

#### **`18. DEVELOPMENT ROADMAP`**

- Incremental repository indexing.
- Automatic detection of modified, added, and deleted repository files.
- Improved source attribution and retrieved-chunk traceability.
- Combined context from multiple repositories.
- Multi-branch repository navigation and comparison.
- Read-only and write-enabled repository permission profiles.
- Approval gates before edit, commit, push, or synchronization operations.
- Improved embedding, chunking, ranking, and retrieval evaluation.
- PDF and office-document extraction.
- Persistent server-side conversation history.
- Local long-term memory modules.
- Profile import and export.
- Versioned Custom LLM profile schema.
- Full JSON Schema validation for profile documents.
- Profile schema migration between application versions.
- Authentication and role-based access control.
- Model selection through the browser interface.
- GPU, VRAM, memory, context, and runtime monitoring.
- Conversation export in Markdown and JSON.
- Support for additional local inference runtimes.
- Sandboxed tool execution with explicit permissions.
- Controlled agentic workflows.
- Multi-node local AI orchestration.


</details>

<a id="conclusion"></a>

<details>
<summary><strong><code>19. CONCLUSION</code></strong></summary>

---

#### **`19. CONCLUSION`**

KUZAI AI transforms local model inference into a complete and independently operated local AI environment.

It combines local chat, replaceable GGUF models, file upload and analysis, controlled web search, source-aware answers, local voice synthesis, custom profiles, system-prompt control, Git-RAG retrieval, controlled repository operations, runtime supervision, and local storage.

Its modular architecture keeps the model runtime, search engine, voice engine, repository service, web interface, and storage layers understandable and replaceable.

The objective is not to freeze every component. The objective is to ensure that each component can remain auditable, maintainable, replaceable, and controlled by the operator.

> **KUZAI AI is not only a local chatbot. It is a foundation for independently operated AI infrastructure.**


</details>

<details>
<summary><strong><code>THE KUZ NETWORK MAINTENANCE</code></strong></summary>

---

#### **`THE KUZ NETWORK MAINTENANCE`**

The ChatGPT operator command `MAJ-THEKUZNETWORK` coordinates review of all nine canonical repositories -->

- [Mini-Kuzai](https://github.com/Kusanagi8200/Mini-Kuzai)
- [Mini-Kuzai_YOUTUBE](https://github.com/Kusanagi8200/Mini-Kuzai_YOUTUBE)
- [KUZAI.ORG-VS2](https://github.com/Kusanagi8200/KUZAI.ORG-VS2)
- [KUZ-DIN](https://github.com/Kusanagi8200/KUZ-DIN)
- [KUZAI-CHAT](https://github.com/Kusanagi8200/KUZAI-CHAT)
- [KUZAI-AGENTS](https://github.com/Kusanagi8200/KUZAI-AGENTS)
- [KUZAI-MONITOR](https://github.com/Kusanagi8200/KUZAI-MONITOR)
- [KUZAI-TRAIN](https://github.com/Kusanagi8200/KUZAI-TRAIN)
- [Kusanagi8200](https://github.com/Kusanagi8200/Kusanagi8200)

Each invocation audits current code/configuration dependencies, README files, current documentation and cross-project links. Repositories with no verified change are reported as `NO CHANGE`; frozen historical evidence is not rewritten.

See [MAJ-THEKUZNETWORK.md](MAJ-THEKUZNETWORK.md).


</details>

---

##### **`THE KUZ NETWORK - KUSANAGI8200 - @2026`**
