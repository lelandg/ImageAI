# Changelog

All notable changes to ImageAI will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.52.2] - 2027-01-02

- Security update for the Pillow image library.

Council review: astra and neon on 636cb10. astra clean; neon noted that no regression test failed on 13.0.0, fixed in b695c07. gitleaks passed. osv-scanner with no exceptions: no issues found.

AI-Model: claude-opus-5-6

## [0.52.1] - 2026-12-27

- Security updates for the HTTP, form-upload and virtual environment libraries.

Dependency manifests only, so no council review (local review in a comment). gitleaks ran in the pre-commit hook.

AI-Model: claude-opus-5-6

## [0.52.0] - 2026-12-26

- ImageAI now supports Python 3.14, including `rembg` background removal in the Sprite tab.
- The installation guide recommends Python 3.14, says which optional installers still need Python 3.12, and gives working setup and start commands for each system.

AI-Model: claude-opus-5-6

## [0.51.3] - 2026-12-22

- Gemini Omni video works again: it now uses Omni 1.2 Flash instead of a preview model Google has shut down.
- Updated the default Claude, GPT and Gemini models to the current versions.
- Removed retired models from the model lists: Gemini 2.0 Flash and Flash-Lite, Claude Opus 4 and Claude 3.7 Sonnet.
- Fixed Gemini image analysis and glyph identification for Google Cloud sign-in, which failed with current models.

## [0.51.2] - 2026-11-28

- Fixed: closing the Layout tab while system fonts were still loading could crash the app.
- Fixed: the in-app Sprite ML installer now asks for the same MediaPipe and rembg versions as `requirements-sprite-ml.txt`.

## [0.51.1] - 2026-11-28

- Fixed: JSON-mode requests to LM Studio (sprite action cards, video LLM sync) no longer fail with HTTP 400.

## [0.51.0] - 2026-11-18

- Chat and prompt features no longer depend on LiteLLM. They call OpenAI, Anthropic, Google Gemini, Ollama and LM Studio through a small built-in adapter.
- Fixed OpenAI calls with current GPT models, which were sent a parameter those models reject.
- Vertex AI now defaults to the global location, where current Gemini models are served.
- Prompt enhancement and video prompt generation now work with Anthropic, Google, Ollama and LM Studio where they previously fell back without an error.
- Google Cloud login now works across the chat features: requests go to Vertex AI in the project saved in Settings, and the login token is no longer sent as an API key.
- An API key is never sent to a different provider than the one it belongs to, and a warning is logged when a key would travel over plain http to another machine.
- New automated tests for local LM Studio and Ollama servers; see Docs/Testing-LLM.md.

## [0.50.2] - 2026-11-12

- File > Save, Save As and Open now work on the Video tab, and no longer do nothing on the Layout tab.

skip-auto-fix

## [0.50.1] - 2026-11-05

### Security

- Raised the pygments floor to 2.20.0 for the local Stable Diffusion extras,
  clearing a ReDoS advisory (CVE-2026-4539) that reached pygments through
  transformers. Existing environments kept the vulnerable 2.19.2 until now.
- MuseTalk lip-sync now loads its model checkpoints only through PyTorch's
  restricted loader, which refuses to run code embedded in a checkpoint. The
  restriction is set explicitly, so an environment variable cannot turn it off.
- MuseTalk refuses to load models on PyTorch older than 2.6, where the
  restricted loader can be bypassed (CVE-2025-32434). The error names the fix.
  On such a PyTorch, MuseTalk now reports itself unavailable up front, so lip-sync
  is skipped cleanly. MuseTalk's own installer still pins PyTorch 2.4.1, so it
  stays unavailable until the installer is updated.
- The 18 local Stable Diffusion advisories that have no upstream fix (torch,
  transformers, diffusers, accelerate) are documented with their impact on
  ImageAI in `Docs/Snyk-Exceptions.md`. None is suppressed.

### Fixed

- The DWPose body-detection model loads again on PyTorch 2.6 and later. It had
  failed under the restricted loader that newer PyTorch uses by default.

## [0.50.0] - 2026-11-04

### Changed

- **Python 3.11 to 3.13 is now required.** Python 3.10 is no longer supported:
  the security floors below have no advisory-free release for it.
- Security scanning runs on every pull request: osv-scanner over every
  manifest and workflow, plus gitleaks for secrets. Dependabot proposes
  grouped updates, and CodeRabbit reviews each push. osv-scanner reads a
  trusted configuration from outside the checkout, so a pull request cannot
  silence its own findings.

### Security

- Raised dependency floors to the lowest release that clears each published
  advisory: aiohttp, Jinja2, nltk, pyasn1, PyJWT, python-multipart, requests,
  setuptools, tqdm, virtualenv, OpenTelemetry API, httpx2 and httpcore2.
- The optional local Stable Diffusion install now requires torch 2.13.0,
  Transformers 5.10.0, diffusers 0.38.0 and accelerate 1.15.0 or newer.
  These clear checkpoint path-traversal, remote-code and deserialization
  advisories.
- The Sprite ML extras file and the in-app **Install ML backends** action now
  carry the certifi and idna security floors.

## [0.49.5] - 2026-10-23

### Fixed

- Raised the Pillow floor to `>=13.0.0`. Pillow 12.3.0 has 39 security
  advisories, including a JPEG decoder heap overflow (GHSA-8g5g-8vmr-9782), and
  all are fixed only in 13.0.0. New regression tests confirm that malformed
  `Image.merge` input and rank filters on zero-size crops raise errors instead
  of crashing the process.
- Raised the Sprite ML rembg floor to `>=2.0.86`, in both
  `requirements-sprite-ml.txt` and the in-app **Install ML backends** action.
  Earlier rembg releases pin `pillow<13` and so forced the vulnerable Pillow.
- Added security floors for two transitive dependencies that the manifests
  left unbounded: anyio `>=4.14.2` (CVE-2026-64847, CVE-2026-63374) and fsspec
  `>=2026.6.0` (CVE-2026-104851).

## [0.49.4] - 2026-10-21

### Fixed

- Raised the certifi security floor to `>=2026.10.19`. Earlier bundles trust
  emSign ECC Root CA - G3, whose intermediates were revoked for key compromise
  (upstream GHSA-6q48-6c7w-9gw2, critical). requests, httpx, and the Google
  client libraries check provider TLS, and so API-key traffic, against this
  bundle. 2026.10.19 removes that root and keeps the three unaffected emSign
  roots that 2026.10.18 dropped by mistake.
- The release is younger than the seven-day package-age window, so this is an
  approved exception. An artifact audit confirmed the PyPI digest, a
  version-only code change, and the single removed root. It also confirmed the
  bundle is byte-identical to upstream tag `2026.10.19`, with Trusted Publisher
  provenance. A new fingerprint regression test guards the bundle.

## [0.49.3] - 2026-10-21

### Fixed

- Raised the filelock security floor to `>=4.2.1`. Upstream fixed 17
  CVE-flagged lock-handling advisories in that release, including
  GHSA-v4x8-3wr5-3wq8 (high). filelock reaches ImageAI through huggingface-hub
  (tokenizers, local Stable Diffusion). The floor is repeated in
  `requirements.txt` for Snyk SCM. A new regression test covers the
  truncate-on-foreign-file fix (GHSA-69hj-f68j-2879).
- The certifi floor (`>=2026.10.19`, for upstream GHSA-6q48-6c7w-9gw2) waits
  until that release clears the seven-day package-age rule on 2026-10-27.

## [0.49.2] - 2026-10-21

### Fixed

- Security dependency bounds for October advisories (#54): urllib3 `>=2.8.0`
  and multidict `>=6.9.1`, and LiteLLM pinned to the patched 1.101 line
  (`>=1.101.3,<1.102`). The pin excludes later releases still affected by
  SNYK-PYTHON-LITELLM-20840177. The floors are repeated in `requirements.txt`
  because Snyk's SCM resolver ignores constraint files.
- Renewed the SDK-only LiteLLM proxy Snyk exceptions through 2026-11-20 after
  they expired on 2026-10-19, and added three later proxy-only advisories
  (17391455, 20257373, 20840174). Raw scans of LiteLLM 1.101.6 and 1.105.1
  confirm none of the six has an upstream fix. ImageAI uses only the SDK and
  never runs the proxy. Rationale and evidence: `Docs/Snyk-Exceptions.md`
  and `Notes/2026-10-21-snyk-litellm-reassessment.md`.

## [0.49.1] - 2026-09-19

### Fixed

Upgrade direct and transitive dependency security floors, remove unused MoviePy so patched Pillow can install, and update Pretty-MIDI for current Setuptools. Migrate Sprite matting and Character Animator pose/face detection to MediaPipe Tasks so patched Protobuf is supported, with verified first-use model downloads and model-cache relocation support. Preserve alpha-mask and landmark output contracts and guard the reproduced Windows CPython 3.12 native import failure.

Document three approved, expiring LiteLLM proxy advisory exceptions for ImageAI's SDK-only integration. Isolate ordinary tests from OS keyring credentials and correct a Windows-only test collection guard.

## [0.49.0] - 2026-09-05

### Added
- Expose the complete Sprite workflow through 36 discoverable CLI operations with JSON request schemas, machine-readable results and explicit provider calls.
- Create and edit projects, references, action cards and frames; retain persistent undo/redo and accepted RGBA edits across reprocessing.
- Generate, import and process animations; export seven formats and eight engine presets, with previews, chromakey tools and optional ML backend management.
- Add an offline command workbench, complete CLI guide and a credited Lumen GIF with source assets and a reproducible local CLI build.

### Fixed
- Preserve accepted media during failed or cancelled imports and generation, reject uncertain generated-sheet slicing, and guard project writes with OS locks.
- Write metadata sidecars for explicit, numbered, automatic and streaming CLI image outputs.

## [0.48.0] - 2026-09-05

### Added
- Sprite background choices now include preserved source backgrounds, transparency, and a chosen solid GIF color. Solid exports reserve the exact background palette color and record the selection in metadata.
- Sprite projects can be searched and opened by name, copied with their media using Save As, and restored when the Sprite tab is reopened. Managed project references follow changes to the image-storage root.

### Fixed
- Original-background exports now honor the same crop, padding, anchor, and exact HD/pixel canvas sizes as other modes, including profile palette and upscaling settings.
- Background changes invalidate affected processing caches, and export refuses unavailable or stale profile output instead of silently using old frames.
- Opening a lazy tab no longer triggers initialization of neighboring tabs. Malformed project listings and failed project copies are handled without losing existing projects.

### Changed
- Layout and Help initialize when first opened, with startup timing checkpoints recorded in the application log.

## [0.47.1] - 2026-09-04

### Fixed
- A cancel during a re-render left the card stuck at "rendering" and out of
  the queue. The queue now tracks whether the current run produced a clip
  instead of reading the old clip record that a re-queued card keeps.
- Veo loop conditioning applied to every card, so a one-shot action (attack,
  hurt, death) was rendered with the plate as first and last frame and forced
  to 8 s. It now applies only when the action loops, as the Omni path already
  did, and the clip record stores the applied value.
- Deleting a sprite project removed whatever directory the project file sat
  in. A project file opened from another folder could delete that folder.
  Delete now refuses any directory outside the sprite projects root and
  sends the directory to the recycle bin when the platform has one.
- Frame-strip edits (delete, reorder, duration) were not saved, and closing
  the tab did not autosave. Both paths now persist the project.
- The processing panel's Run pipeline and the Render (image) route could
  start while the render queue ran the same pipeline on its own thread. Both
  now refuse until the queue is idle, as export already did.

### Security
- A sprite action id from a project file is validated as one path segment
  (letters, digits, `_`, `-`; 1 to 64 characters) on load and again before
  any stage directory is removed, so a crafted id cannot reach outside the
  project.
- Engine-preset GIF file names sanitize the tag name, so a tag containing a
  path separator cannot write outside the export directory.
- The repo `AGENTS.md` again states the prompt-injection rule for issue and PR
  text, the `pull_request_target` ban, the no-credentials-in-shell rule and
  the log-every-user-facing-error rule.

## [0.47.0] - 2026-09-04

### Added
- **Sprite tab.** A new tab turns one character image into game-ready sprite
  animations. The Character panel takes the source image, normalizes it onto a
  transparent canvas, builds a chroma plate and an optional turnaround pack.
  Action cards come from an LLM contract (Strict v1.0, with a tolerant parser)
  or by hand, and a sequential render queue sends each card to Gemini Omni or
  Veo with loop conditioning, cost rows and mid-render cancel.
- **Sprite processing pipeline.** Stages run in order and cache by fingerprint:
  ffmpeg frame extraction (every N, target fps, exact N), chroma key from
  (Cb,Cr) distance with despill and edge decontamination, ML matting backends
  (mediapipe, rembg) with an install dialog, difference mattes from white and
  black pairs, alpha choke, feather and despeckle, a stabilize stage that crops
  every frame to one union content box, an `hd` profile and a `pixel` profile
  with integer fit, shared palette, palette lock and none, Bayer or Floyd
  dither.
- **Sprite frame workspace.** Frame strip with reorder, duplicate, delete,
  insert, per-frame overrides and undo snapshots. Preview player with loop
  modes and a seam meter. Pixel view with integer zoom, grid, checkerboard and
  color pick. Non-destructive AI retouch of a region or a whole frame through
  Gemini or gpt-image, with provenance.
- **Sprite image route.** Sheet generation through an image model (Gemini
  aspect kwarg, gpt-image 3:1 custom size), slicing, an edit chain with
  optional matte pairs, and Sprite Pose Steps as a strict LLM contract with a
  fallback.
- **Sprite export.** PNG sequences, transparent GIF, grid sheets with an
  Aseprite JSON sidecar, TexturePacker JSON, Godot 4 SpriteFrames `.tres`, a
  native `.aseprite` writer, and eight engine presets that export in one call
  and reconcile fps. Every written file gets a sidecar and the manifest lists
  them all.
- Sprite projects persist as `project.iasprite.json` with a project manager,
  named generation configs, a cost ledger and a snapshot undo stack. Sprite
  storage paths join the migration journal.
- The Help tab renders the new Sprite section of the README, and a test guards
  every TOC anchor against both the app slugger and GitHub's.
- Veo and Omni polling loops take a `cancel_check` hook.

### Changed
- Tab order is Image, Sprite, Video, Layout, Settings, Templates, Help,
  History.
- De-jitter in the sprite stabilize stage is off by default. It registers
  every frame to the first frame by its alpha mask, which removes camera
  jitter but shifts a character whose pose changes. Turn it on for footage
  with camera jitter only. When it is on, a shift can never move a subject
  pixel off the canvas.
- The sprite render queue stops at the stabilize stage on purpose; export runs
  the missing or stale `hd` and `pixel` stages itself, because the pixel stage
  locks the project palette on its first run.
- The chroma key samples the clip's own border color when no key color is
  set, so a plate that came back muted, white or gray still keys. Neutral keys
  use luminance, pillarbox bars are cleared, and a muted key gets a clamped
  tolerance. The key stage warns when the key removes under 1% of a frame.
- Aspect ratios offered for sprite renders are the ones the chosen provider
  accepts; an illegal ratio is refused before a worker starts.

### Fixed
- Sprite exports lost part of the character. The de-jitter step pushed frames
  off the fixed canvas (one frame lost 20% of its opaque pixels). See Changed.
- A provider change from the Settings combo left the model list on the
  previous provider, so the next generation sent a foreign model id (for
  example gpt-image-2 to Google, which answers 404). The Settings combo now
  runs the Image tab handler, saved provider and model pairs restore provider
  first, and a model that does not belong to the current provider is refused
  before a paid call.
- A cached provider ignored new credentials. `get_provider()` cache hits now
  reconfigure the instance and drop its SDK client, every Google and OpenAI
  entry point rebuilds the client lazily, and every spelling of an auth mode
  normalizes to one value. This ends the "No client configured" error after a
  key was added in Settings.
- API keys could reach the log. Every log sink now redacts secrets, the
  LiteLLM console handlers in the GUI carry their own filter, and the CLI
  lyrics path no longer prints a raw traceback to stderr.
- The Video tab showed the "Provider Removed" dialog at every start. Only the
  open paths wrote the last-project key; New Project and Save now maintain
  it, and a project saved with Sora moves to Gemini Omni in the project file.
- Sprite export dialog: the options pane scrolls, the dialog keeps a minimum
  width only, and its geometry persists.
- Sprite action cards resolve a real chat model through the model registry
  instead of the family name.
- Many worker lifetime fixes in the sprite GUI: finished workers are freed,
  orphaned workers survive garbage collection and count as busy until reaped,
  panel workers shut down before a project switch, and stale worker events
  are dropped after release.
- `write_image_sidecar` catches real exceptions on its failure path.

### Documentation
- Root-level guides (Veo duration, HuggingFace auth, Linux video tab, MIDI
  karaoke, Ollama setup, video tab logging) moved into `Notes/`.

## [0.46.0] - 2026-08-24

### Removed
- Remove the broken Batch Jobs tab and the empty Generate menu from the GUI. Batch work now runs through the CLI (`--layout-fill`, batch prompts). The `imageai-cli` skill docs no longer list the removed GUI entry points.

### Fixed
- Re-anchor video project media paths after a storage move, so existing projects open with their clips and images intact from the new root.
- Normalize screenshot asset paths in project files, so screenshots resolve on both Windows and WSL.

### Fixed
- A storage move that failed, that the user cancelled, or that the user
  answered "Later" to left the running app degraded. The move releases open
  file handles before it starts, and nothing took them back: the Midjourney
  watcher stayed off, the video History tab loaded nothing, and "Create
  Restore Point" failed with a raw `NoneType` message for the rest of the
  session. Every path that keeps this process running now restores what it
  released, so "Nothing was changed" is true for in-process state as well as
  for the files on disk. The History tab also reopens its events database on
  the next access.
- An unreachable storage root found after startup was written to the log
  twice, once by the path resolver and once again by the Settings tab.
- The Settings row in Storage Locations could never show its "Unavailable"
  marker. The Settings root resolves before the Settings tab exists, so the
  warning it raised was already gone by the time the tab read it. Each row now
  compares the configured root with the root in use, which works for all four
  groups.
- A storage move that ended in an unexpected error — a destination that was
  unplugged after the check, a progress dialog Qt tore down mid-copy — left the
  released file handles released, showed no message, and wrote the failure only
  to the crash log. The move now reports the error in a dialog and takes the
  handles back, so the app stays usable.
- The confirmation dialog promised a copy and a verification for every move.
  A move within one drive renames the folders instead, which copies nothing and
  verifies nothing. The dialog now describes both moves, so the promise matches
  the work that runs. It also no longer promises to "verify every file": the
  copy path checks that every file arrived, which is not a check of the bytes
  in each file, and the sources are deleted after it passes.
- Models downloaded from Settings → model browser went to the shared
  HuggingFace cache in your home folder, whatever the Models location said.
  That cache stays where it is on purpose, because other HuggingFace tools read
  it, so every Models move left those downloads behind. The model browser now
  downloads under the Models root, and a guard test fails the build if any file
  builds a HuggingFace cache path by hand again.
- A storage move that finished, and then hit an error while the Settings tab
  updated itself, was reported as "The move stopped with an unexpected error.
  Check both folders before you try the move again." By then `config.json` held
  the new location and the originals were gone, so the advice would have moved
  the data out of the folder it had just reached. A finished move now says so,
  names the new folder, and asks for a restart.
- A group whose folder could not be reached — an unplugged drive, an offline
  share — still offered its Move button. The move would have run from the
  default location and written the new folder over the recorded one, which
  erases the only record of where the offline data is. The button is now
  disabled for that group, and it explains what to reconnect.
- A move that could not delete an original folder still reported "Move
  complete". Windows refuses to delete a file this process holds open, so a
  second copy of the data stayed on the old drive with nothing to point at it.
  The completion message now names every folder the move left behind.
- A `config.json` that could not be read, and a `config.json` that could not be
  written, were both silent. Startup quarantines an unreadable file, which
  takes the stored API keys and the recorded storage locations with it, and a
  failed save drops every setting change of the session. ImageAI now reports
  each problem once, and names the preserved copy.

## [0.45.0] - 2026-08-11

### Added
- **Configurable storage locations.** Four Move buttons in Settings relocate
  Images, Video, Models, and Settings data to any folder, so a large model or
  video library no longer has to sit on the system drive. Each row shows the
  current folder and its measured size, measured off the UI thread. A move
  within one drive renames the folders and finishes at once. A move to another
  drive copies the data, checks that every file arrived, writes the new
  location to `config.json`, and removes the original only after that check
  passes. `config.json` itself
  never moves — it is the anchor that records where everything else lives. The
  machine-wide HuggingFace cache in your home folder never moves either. Other
  HuggingFace tools read that cache, and a move makes them download every model
  again.
- A single path resolver (`core/paths.py`) now owns every data location.
  `get_data_paths()` returns the resolver, and a guard test fails the build if
  any module builds a data path by hand again.

### Fixed
- The Google provider wrote its debug dumps to a hardcoded developer home
  directory, so on every other machine the dumps went to a path that did not
  exist.
- MuseTalk resolved its install directory with its own platform rules: it
  ignored `%APPDATA%` on Windows and disagreed with every other subsystem on
  Linux. It now uses the shared Models location.

### Changed
- The log directory, ImageAI's own HuggingFace download folder, video projects
  and caches, style and layout data, history and session files, and the
  batch-job ledger all resolve through the new path layer. A fresh install
  writes exactly where it wrote before.
- An unreachable storage root — an unplugged drive, an offline share — falls
  back to the default location, logs a warning, and marks that group's row in
  the Settings tab as unavailable. The configured path takes effect again as
  soon as the location returns, because the fallback is never written to disk.

## [0.44.1] - 2026-08-04

### Fixed
- CLI `--size` now reaches the Google provider: `--size 2160x3840` with Nano Banana Pro selects the 4K tier and the right aspect ratio instead of silently generating a 1K image. The GUI was unaffected.
- `edit_image` (CLI `--reference` path) on Google now honors sizing via `image_config` (aspect ratio, and the 1K/2K/4K tier on Nano Banana Pro); without an explicit size it keeps following the input image as before.
- The CLI only forwards `--size`/`--custom-size` when explicitly given, so each provider's own default resolution wins on unsized runs.

## [0.44.0] - 2026-08-03

### Added
- Unified LLM parameter validation layer (`core/llm_params.py`): every chat
  call now populates, validates, and corrals its parameters against curated
  per-model rules (clamp out-of-range values, drop unsupported ones with a
  logged warning, error on nonsense). Registry-backed output-token caps and
  automatic `max_tokens` → `max_completion_tokens` renaming for OpenAI
  reasoning models.
- Live API boundary test suite (`tests/test_live_llm_params.py`, pytest
  marker `live`, gated by `IMAGEAI_LIVE_TESTS=1`) verifying documented
  parameter limits against the real Anthropic, OpenAI, and Gemini APIs,
  plus 26 offline unit tests for the rules engine.
- CLI: `--lyrics-temperature` is validated against the chosen model —
  corralled values print a warning; invalid values exit with an error.

### Fixed
- Style analysis no longer fails with an Anthropic 400 ("`temperature` is
  deprecated for this model") on Claude 5-family models — the layer drops
  sampling params these models reject (LiteLLM's own table is wrong here,
  so `drop_params` never protected us).
- Lyric timing sync: two silent failures that degraded every LLM sync to
  estimation — a nonexistent `PROVIDER_PREFIXES` attribute (AttributeError
  swallowed by broad except) and a `generate()` keyword mismatch in
  duration estimation (TypeError swallowed likewise).
- Storyboard generation and lyric sync now send the required `anthropic/`
  route prefix for Claude models instead of bare model IDs.

### Changed
- Removed all scattered per-model request hacks (GPT-5 `temperature=1.0`
  forcing and token-param ternaries, duplicated across five dialogs and
  engines) in favor of the central rules table.

## [0.43.0] - 2026-07-29

### Added
- **Curved text for layout overlays** — caption and SFX overlay text can now follow an editable curve (a single quadratic Bézier), rendered per-glyph along the arc identically on the GUI canvas, PNG, and PDF export. Stored in the project JSON as an SVG d-string (`"text_path": "M x y Q cx cy x y"`); old projects are unaffected and forward files degrade gracefully to straight text.
- **Text outlines** for curved text: new `TextStyle.outline_px` / `outline_color` draw a stroke around the glyph fill — the classic gold-with-dark-outline book-cover look.
- **GUI curve editing**: a "Curve text" toggle in the overlay inspector seeds a gentle arc sized to the text; with "Edit on canvas" enabled, drag the two end handles and the amber bow handle to reshape it. Outline width/color controls sit alongside.
- **AI designer support**: the layout designer LLM can author `text_path` (and now passes `rotation` through) on caption/sfx overlays.

### Changed
- Overlay font resolution now honors the `family` list as a true fallback chain (first family installed wins) instead of always taking the first entry.
- `letter_spacing` is honored for curved text.

### Fixed
- Role-styled curved text seeded from the GUI is centered on its arc instead of inheriting the roles' left alignment.
- Repeated no-op edits in the outline controls no longer pile up undo snapshots.

## [0.42.0] - 2026-07-27

### Added
- Style Manager polish: the style list now shows each style's exemplar as a thumbnail, drag-and-drop image files straight onto the reference grid, and the dialog remembers its size and your vision LLM provider/model between sessions.
- Styles analyzed in the GUI now record their provenance (which LLM, when, from how many images), matching CLI-created styles.
- Creating or editing a style now refreshes the style picker on every surface (Generate tab, video workspace), not just the one that opened the manager.

### Fixed
- Smart merge no longer freezes the GUI for up to ~14 seconds when the LLM is flaky — it makes a single attempt and falls back to plain concatenation immediately.
- `--style-create` works without PySide6 installed: the LLM response parser moved into `core`, so CLI-only environments no longer die with a misleading "No module named 'PySide6'".
- `styles.json` is written atomically (temp file + rename), so a crash mid-save can no longer truncate the index of all styles.
- Hardened handling of malformed or hostile style records: non-string reference entries no longer raise, filenames containing ".." (e.g. `a..b.jpg`) are accepted while traversal is still rejected, deleting a record with an unsafe id cleans the index without touching the filesystem, and the manager dialog skips unsafe paths in its thumbnail and duplicate flows.
- Closing the Style Manager while an analysis is running no longer leaks the app-wide input blocker (which could spam errors and eventually crash the app).
- The `--video` CLI sidecar now records `style_applied` as the same structured block image sidecars use (id, name, smart-merge flag, exemplar counts) instead of a bare id string.

### Changed
- Test coverage for the remaining Custom Styles gaps: `--batch --style` submissions, the live Analyze flow through a real worker thread, and orphan-worker detach on dialog close (issue #37).

## [0.41.0] - 2026-07-26

### Added
- **Custom Styles** — derive a reusable named style from any number of your own reference images using an LLM vision analysis, then apply it to future generations across every provider. Styles combine an editable text descriptor with up to three starred "exemplar" images that Google Gemini and OpenAI gpt-image models receive as reference images (your own reference images always take priority).
  - **GUI**: a Style picker on the Generate tab and video workspace, plus a Style Manager dialog (create, analyze with live progress, star exemplars, duplicate, import/export).
  - **CLI**: `--style-create NAME --style-images <files/dirs/globs>` to derive a style; `--style-list/--style-show/--style-delete` to manage; `--style-export`/`--style-import` to share styles as zip bundles; `--style NAME` applies a style to image generation (`-p`), video (`--video`), and layout fill (`--layout-fill`).
  - **Smart merge** (optional, image generation only): fuses your prompt and the style with the configured LLM, always falling back to plain concatenation if the LLM is unavailable.
  - Image sidecars and video `--json` output record style provenance; history always keeps your original un-styled prompt.
  - New user guide: `Docs/CustomStyles.md`.

### Fixed
- Style zip import sanitizes reference paths (rejects path-traversal entries in shared style bundles).
- Reference-image filename sequencing derives from on-disk files, preventing silent overwrites after removing a non-trailing reference.

## [0.40.0] - 2026-07-01

### Added
- **Gemini Omni video generation parity with Veo 3.1**: Multiple reference images (via `reference_to_video` API field and new `--ref-image` flags up to 3), uploaded-video editing (Files API integration), explicit `video_config.task` field, and `delivery=uri` output mode in CLI and programmatic API.
- **CLI video enhancements**:
  - `--refine-from INTERACTION_ID` — conversational "refine" mode for Omni videos (stream follow-ups to an existing generation).
  - `--edit-video INPUT_VIDEO` — upload and edit an existing video file (Omni only).
  - `--delivery {inline|uri}` — output mode selection (inline base64 or a Files API URI (polled until ACTIVE, then downloaded)).
  - `--ref-image` repeatable up to 3 times for Omni multi-reference support.

## [0.39.0] - 2026-06-14

### Added
- **Model registry integration.** Cloud LLM model IDs (OpenAI / Anthropic / Gemini
  chat models) now resolve at runtime from the ChameleonLabs model registry instead of
  being hardcoded and going stale. New `core/model_registry/` vendors the stdlib-only
  client plus a project wrapper that auto-wires a bundled fallback snapshot
  (`core/model-registry.fallback.json`), so resolution works offline and never blocks
  the UI. Refresh the snapshot with `/model-registry refresh-fallback`.
- `core/llm_models.resolve_model(provider, family, static_default=…)` — runtime resolver
  that accepts app provider aliases (`google`→gemini, `claude`→anthropic) and falls back
  to the bundled snapshot (then a static default) when the registry is unreachable.

### Changed
- **LLM model picker lists are now registry-driven.** `LLM_PROVIDERS` lists lead with the
  current family IDs from the bundled snapshot, followed by a curated tail of still-usable
  older models. Local providers (`ollama`, `lmstudio`) are unchanged. The registry's full
  `available()` list is deliberately not used wholesale (it includes non-chat models).
- Hardcoded default model IDs across the CLI, GUI dialogs, lyrics-to-prompts, prompt
  enhancement, the video prompt/style/end-frame generators, and the font glyph identifier
  now resolve via `resolve_model(...)`.
- Refreshed stale model names in docstrings, CLI `--help`, comments, and the README API
  Reference / usage examples (current IDs and cost-appropriate recommendations).

### Fixed
- Invalid default model ID `claude-sonnet-4-5` (missing date suffix) in the prompt
  generation dialog — now resolves the current Sonnet via the registry.
- `core/prompt_enhancer_llm.py` never applied the required `anthropic/` LiteLLM prefix:
  the prefix map held a stale model ID instead of a prefix, and the code only prefixed
  Google. Anthropic models now get the correct prefix.
- **OpenAI connection errors are now actionable.** `APIConnectionError` / `APITimeoutError`
  previously slipped past the provider's `except` (they don't subclass
  `ValueError`/`RuntimeError`) and surfaced as a bare "Connection error." The OpenAI
  client now sets an explicit long read timeout (for slow `gpt-image-2` "thinking"
  generations), and connection failures are caught and explained — retry-first, with a
  hint to enable "Show thinking progress" or check VPN/antivirus/proxy when an idle
  HTTPS connection is cut mid-generation.
- **gpt-image-2 streaming was completely broken.** `--stream-partials` / the GUI's
  "Show thinking progress" routed through the **Responses API**, passing the image model
  (`gpt-image-2`) as the top-level `responses.stream(model=…)` — which isn't a
  Responses-API model, so OpenAI returned `400 model_not_found`. Streaming now uses the
  **Images API** (`client.images.generate(stream=True, partial_images=N)`), the same
  endpoint as non-streaming generation, and any streaming failure degrades gracefully to
  the non-streaming path instead of hard-failing. Verified end-to-end against the live
  API (partial + final frames).

## [0.38.1] - 2026-05-31

### Fixed
- **Duplicate Claude model entries** from the model-ID refresh. The legacy
  `claude-sonnet-4-20250514` and `claude-3-5-sonnet-20241022` IDs both map to the
  current `claude-sonnet-4-6` alias; the prior mechanical rename left a duplicate
  dropdown entry in `core/llm_models.py` and a **duplicate dict key** in
  `scripts/fetch_model_capabilities.py` (which silently dropped the Sonnet 4
  metadata). Deduped to a single entry/key, moved Haiku 4.5 under the 4.5 series,
  and corrected stale display names.

### Changed
- **In-repo Claude Code skill broadened**: `.claude/skills/imageai-gpt-image-2/`
  is replaced by `.claude/skills/imageai-cli/`, which documents the entire CLI —
  all four providers (Google/Nano Banana, OpenAI, Stability, local SD), every flag
  in `cli/parser.py`, plus lyrics-to-prompts, Batch API, gcloud auth, and key
  management. The gpt-image-2 cheat-sheet is preserved as one detailed section.

## [0.38.0] - 2026-04-22

### Added
- **OpenAI `gpt-image-2` support** (released 2026-04-21) as the default OpenAI image model and top entry in every OpenAI model list.
  - Reasoning via `quality` (`auto`/`low`/`medium`/`high`) — higher quality spends more thinking compute.
  - Custom resolutions up to 3840×2160 via `--custom-size WxH` (edges multiple of 16, aspect ≤ 3:1, pixels 655K–8.3M). Live validator in GUI.
  - Multi-reference compositing via `--reference IMG` (repeatable, up to 10) routed through `/v1/images/edits`.
  - Mask inpainting via `--mask PNG` (alpha PNG, transparent = edit zone).
  - Streaming partial images via `--stream-partials` (uses Responses API + `image_generation` tool with `partial_images=2`). GUI shows live progress in the preview pane when "Show thinking progress" is enabled.
  - Output format control: `--output-format {png,jpeg,webp}`, `--output-compression 0..100`.
  - Moderation knob: `--moderation {auto,low}`.
  - **Batch API**: `--batch` submits jobs asynchronously at 50% discount (24h SLA); `--batch-status JOB`, `--batch-fetch JOB`. GUI exposes submit via `Generate → Submit as Batch Job…` and a "Batch Jobs" top-level tab with per-job check/download.
- `core/image_size.py` — shared `validate_custom_size()` used by both provider (pre-flight) and GUI (live), preventing drift.
- `MODEL_CAPS` capability table in `providers/openai.py` drives every per-model branch in provider, GUI, and CLI from one source of truth.
- `.claude/skills/imageai-gpt-image-2/SKILL.md` — in-repo Claude Code skill so future sessions route gpt-image-2 work through the right CLI flags.
- `GPT_IMAGE_2_SNAPSHOT = "gpt-image-2-2026-04-21"` constant for reproducibility pins.
- Sidecar schema extended (all nullable, forward-compatible): `quality`, `output_format`, `output_compression`, `moderation`, `partial_images_count`, `custom_size`, `reference_images`, `mask`, `model_snapshot`, `batch_job_id`, `usage`.

### Changed
- `QualitySelector` now driven by `MODEL_CAPS[model]["quality_values"]` — for gpt-image-2 shows `Low | Medium | High | Auto`; for dall-e-3 keeps Standard/HD + Vivid/Natural; hides for dall-e-2 / gpt-image-1-mini.
- `ResolutionSelector` gains "Custom…" option with live W/H validator.

### Notes
- gpt-image-2 does NOT support `background=transparent`, `input_fidelity`, the variations endpoint, or `style`. Provider raises actionable errors when any are passed.
- gpt-image-2 requires OpenAI Organization Verification. `validate_auth()` surfaces a clear message when the gate blocks.

### Removed
- **Imagen 3 / Imagen 4 models** from the Google provider (Google Cloud discontinues all `imagen-3.0-*`, `imagen-4.0-*`, `imagegeneration@*`, and `imagetext@*` Vertex endpoints on **2026-06-30**). No longer appear in the model dropdown.
- **Veo 3.0, Veo 3.0 Fast, Veo 2.0** video models (same 2026-06-30 deprecation). No longer appear in the video workspace Veo combobox.
- `providers/imagen_customization.py` — the entire `ImagenCustomizationProvider` module (its only endpoint, `imagen-3.0-capability-001`, is in the discontinuation list).
- `gui/video/video_project_tab_old.py` — unreferenced dead-code file.

### Changed
- **Strict-mode multi-reference image generation** now routes through `gemini-2.5-flash-image` with inline `[N]` tag rewriting instead of the discontinued Imagen 3 Customization API. User-facing `[1] [2] [3] [4]` prompt syntax is preserved — tags are rewritten into natural-language labels (using each reference's `subject_description` when available) before the prompt is sent to Gemini.
- Default Veo model is now `veo-3.1-generate-001`.
- **Automatic config migration:** `video_config.json` files carrying legacy Veo IDs are transparently rewritten on load.
- **Automatic model aliasing:** Saved projects, CLI arguments, and templates referencing any of 14 discontinued Imagen/imagegeneration/imagetext IDs are transparently routed to `gemini-2.5-flash-image` inside `GoogleProvider.generate()`. Resolution is logged at info level when it fires.

### Migration test coverage
- 5 pytest cases in `tests/migration/test_legacy_model_migration.py` cover the Veo config migration (3) and the Imagen model aliasing (2).

## [0.37.0] - 2026-03-02

### Fixed
- **Custom resolution not restored on startup**: Fixed resolution always reverting to square model-max (1K/2K/4K) on restart. Root cause was quality settings restoration emitting `nbpQualityChanged` which called `_set_to_max_for_aspect_ratio()` after resolution was already restored. Fix reorders restore sequence (quality before resolution), saves explicit width/height in UI state, and syncs the resolution selector's internal aspect ratio during restore.

## [0.36.1] - 2026-03-02

### Fixed
- **Reference images not working**: Fix content order to match Google API docs — prompt now comes first in contents list, followed by reference images. Previously images were sent before the prompt, which newer Gemini models no longer handle correctly.
- **response_modalities**: Updated from `["IMAGE"]` to `["TEXT", "IMAGE"]` per [Google documentation](https://ai.google.dev/gemini-api/docs/image-generation) for all image generation config paths.

## [0.36.0] - 2026-03-02

### Fixed
- **Veo model migration**: Replaced deprecated preview endpoints (`veo-3.1-generate-preview`, `veo-3.1-fast-generate-preview`) with GA endpoints (`veo-3.1-generate-001`, `veo-3.1-fast-generate-001`) per Google Cloud deprecation notice (April 2, 2026 deadline)

## [0.35.0] - 2026-02-26

### Added
- **Nano Banana 2 (gemini-3.1-flash-image-preview)**: New Google Gemini flash-tier image model with 2K max resolution and up to 8 reference images
- Model appears in all provider selectors: main Generate tab, Video workspace, Reference Generation dialog, and Character Animator

### Fixed
- `is_nano_banana_pro` model detection now correctly checks for `gemini-3-pro` instead of `gemini-3`, preventing the new flash model from being misidentified as the Pro tier

## [0.34.0] - 2026-02-18

### Added
- **History Tab - Search & Filter**: Search bar filters history by filename, prompt text, provider, and model name
- **History Tab - Date Range Filter**: From/To date pickers to narrow history by date range
- **History Tab - Unlimited Images**: Removed 500-image cap — history now loads all images from disk
- **History Tab - Correct Count**: Dynamic "Showing X of Y images" label reflects filtered vs. total count
- **History Tab - Tablet Support**: Kinetic scrolling via `QScroller` for Wacom pen input; single-selection mode eliminates drag-select conflicts
- **History Tab - Scroll Preservation**: Scroll position saved when leaving the history tab and restored on return; external image detection no longer resets scroll

### Improved
- **History Tab - Architecture**: Replaced `QTableWidget` with `QAbstractTableModel` + `QSortFilterProxyModel` + `QTableView` for virtual rendering and efficient large-dataset handling
- **History Tab - Thumbnail Cache**: Increased from 50 to 200 entries

### Fixed
- History count always showing "500" even when fewer or more images existed

## [0.33.0] - 2026-01-28

### Added
- **Font Generator - AI Glyph Identification**: Multi-provider AI (Anthropic Claude, Google Gemini) identifies ambiguous characters
- **Font Generator - AI Glyph Generation**: Generate missing glyphs matching your font style
- **Font Generator - Row-Column Segmentation**: New method detects rows first, then characters within each row
- **Font Generator - Position Hints**: AI considers vertical position (baseline, x-height, ascender) for better accuracy

### Fixed
- **Font Generator - Character Cropping**: Full-image contour detection prevents tall/slanted characters (/\()) from being chopped at row boundaries
- **Font Generator - Semicolon Positioning**: New partial-descender category positions semicolon with upper dot at x-height
- **Font Generator - Small Glyph Detection**: Reduced minimum area filter to detect small punctuation like periods

### Improved
- **Font Generator - Preview**: Multi-line sample text with each character category on its own line
- **Font Generator - Punctuation Metrics**: Proper baseline and vertical positioning for all punctuation types

## [0.32.0] - 2026-01-24

### Added
- **Character Animator Puppet Creator**: Complete wizard for converting images into Adobe Character Animator puppets
  - AI body segmentation using MediaPipe and SAM 2
  - Cloud AI-powered viseme generation (14 mouth shapes) via Google Gemini or OpenAI
  - Eye blink state generation for natural animation
  - Export to PSD or SVG with Adobe-compatible naming conventions
  - Multi-provider support with real-time cost estimation
  - Cached generation to avoid redundant API calls
  - Step-by-step wizard: Dependency check → Image selection → Body part detection → Viseme generation → Export

- **Font Generator**: Wizard for creating custom fonts from alphabet images
  - Automatic character segmentation (contour-based or grid-based)
  - Auto-detection of character sets (uppercase, lowercase, digits)
  - Vector tracing with configurable smoothing levels
  - Font metrics calculation with proper baseline and spacing
  - Export to TTF and OTF formats via fonttools
  - Real-time preview using generated font
  - Settings persistence across sessions

### Documentation
- Added comprehensive user documentation for Character Animator Puppet Creator
- Added comprehensive user documentation for Font Generator

## [0.31.0] - 2025-12-05

### Added
- **Gemini 3 Pro LLM**: Added `gemini-3-pro-preview` to Google LLM models for prompt enhancement and analysis
- **Ask About Files - File Memory**: Dialog now remembers attached files between sessions
  - Files are automatically restored when reopening the dialog
  - Session persistence saves and restores last used files
- **Ask About Files - History File Restore**: Double-clicking history items now restores the actual files
  - Full file paths are saved to history metadata
  - Files are restored if they still exist on disk
  - Shows warnings for missing files

### Fixed
- **Anthropic Image Size Limit**: Fixed "request_too_large" error when analyzing multiple images with Anthropic/Claude
  - Images are now automatically resized and compressed for Anthropic (max 1.15 megapixels, JPEG compression)
  - Transparent images are composited on white background before compression
  - Logs show compression details (e.g., "500KB → 120KB")

### Changed
- **Gemini Image Model**: Updated default from `gemini-2.5-flash-image-preview` to `gemini-2.5-flash-image` (production model)
- **LLM Model Updates**:
  - Added `gemini-3-pro-preview` (newest Gemini model)
  - Added `gemini-2.0-flash-lite` to model list

## [0.30.0] - 2025-12-05

### Changed
- Bump version to 0.30.0: OpenAI Sora 2 video generation integration
- Merge branch 'main' of https://github.com/lelandg/ImageAI
- Expand OpenAI provider and add Sora 2 video integration
- Merge pull request #2 from lelandg/claude/sora-2-research-notes-01YCzpjRuU2yAx7Fo7ku3HKA
- Add Sora 2 research notes from ChatGPT
- Add multi-file attachment support for LLM dialogs
- Re-enable generate button after safety filter block
- Improve feedback handling in GoogleProvider
- Add 'Use Current Image' as reference and improve crop handling
- Add integration plans and update Google provider

## [0.29.0] - 2025-12-02

### Changed
- Bump version to 0.29.0: Gemini 3 Pro quality tiers & UI improvements
- Track last edited field in ResolutionSelector
- Improve error handling for image generation failures
- Add logging for API key retrieval and usage
- Add Nano Banana Pro usage guide and update settings

## [0.28.0] - 2025-11-27

### Added
- **Claude Opus 4.5 Support**: Added `claude-opus-4-5-20251101` to Anthropic LLM models for prompt enhancement and generation
- **Nano Banana Pro Auth Check**: When selecting the Gemini 3 Pro Image model (Nano Banana Pro) with Google Cloud authentication, ImageAI now warns that API key authentication is required and offers to switch automatically if an API key is configured

### Documentation
- **README**: Added note clarifying that Nano Banana Pro requires API key authentication (gcloud/ADC not supported)

## [0.27.0] - 2025-11-20

### Fixed
- **Suno Package Import**: Fixed issue where selecting a Suno package zip file would only import one component. Now correctly populates both audio and MIDI fields simultaneously when imported via either button.

### Documentation
- **GEMINI.md**: Comprehensive update incorporating operational guidelines from `.claude/CLAUDE.md`, adding sections for code navigation, agent workflows, plan file management, and detailed debugging procedures.

## [0.26.0] - 2025-11-15

### Added

#### History Tab Enhancements
- **Reference Image Column**: New column in history table shows reference image indicators
  - 📎 icon displays when reference images were used
  - Count badge shows number of references (e.g., "📎 3" for 3 images)
  - Tooltip displays reference image filenames and types
  - Supports both new multi-reference format and legacy single reference format
  - Helps track which generations used reference images for style/subject consistency

#### Edit Mode for Generated Images
- **Edit Mode Button**: New "Edit Mode" button in image tab for enhancing/modifying existing images
  - Load any generated image from history for editing
  - Automatically loads original prompt and metadata
  - Preserves generation settings (provider, model, resolution)
  - Streamlined workflow for iterative refinement

#### UI/UX Improvements
- **Double-Click History Loading**: Changed history loading from single-click to double-click
  - Prevents accidental loading when browsing history
  - More intuitive interaction pattern
  - Single-click still shows preview
  - Improved user experience and reduced errors

- **Thumbnail Hover Preview**: Image preview now only shows when hovering over thumbnail column
  - Less intrusive preview behavior
  - Cleaner interface when browsing non-thumbnail columns
  - Faster navigation through history
  - Preview appears instantly on thumbnail hover

- **Dynamic Provider Refresh**: Provider combo boxes automatically update when API keys are saved
  - No restart required to see newly configured providers
  - Instant availability of providers after adding API keys
  - Signal-based architecture for real-time UI updates
  - Affects both Image tab and Settings tab provider selectors

#### Development Tools
- **run.sh Script**: Added setup and execution script for Linux/macOS
  - Automatic virtual environment creation if needed
  - Dependency installation check
  - One-command project launch
  - Simplified developer onboarding

### Changed

#### Video Tab Improvements
- **Minimum Clip Duration**: Reduced minimum video clip duration from 10s to 4s
  - Supports models that can generate shorter clips (Veo 3.0/3.1)
  - Better flexibility for fast-paced video content
  - Updated tooltip to reflect 4-second minimum
  - Improved pacing control for lyric-synced videos

#### Video Generation Fixes
- **Veo 3.0/3.1 Clip Duration Handling**: Fixed duration handling and trimming for Veo models
  - Correct handling of clip durations for different Veo versions
  - Improved trimming logic to match target scene lengths
  - Better synchronization with MIDI timing
  - Prevents duration mismatches in final video output

### Technical
- Added `api_keys_updated` Signal to MainWindow for provider refresh
- New `_refresh_provider_combos()` method for dynamic provider list updates
- Enhanced history table with 8th column for reference indicators
- Reference tooltip builder supports both `imagen_references` and legacy `reference_image` formats
- Updated workspace widget duration spinner range to 4-600 seconds

## [0.25.0] - 2025-11-12

### Added

#### Semantic Search and Tag System for Prompt Builder
- **Intelligent Search**: Semantic search powered by AI-generated metadata
  - Search across Artists, Styles, Mediums, Lighting, and Moods simultaneously
  - Semantic matching finds items by concepts, not just exact names
  - Cultural keyword recognition for pop culture references
  - Tag-based discovery with fuzzy matching for typos
  - Popularity scoring prioritizes well-known items in results
- **Auto-filter by Default**: Search filters dropdown options as you type (300ms debounce)
  - Can be disabled for manual search (press Enter or click Search button)
  - Real-time result counter shows matches per category
  - Clear filters button restores all items
- **Metadata System**: Comprehensive metadata file (`data/prompts/metadata.json`)
  - Semantic tags for each artist, style, mood, medium, lighting option
  - Cross-category relationships (artists ↔ styles ↔ moods)
  - Cultural keywords for natural language search
  - Era information and popularity scores
  - Descriptions for each item
- **Tag Generation Script**: `scripts/generate_tags.py` utility
  - Uses AI (Google Gemini or OpenAI) to generate semantic metadata
  - Resume capability - save progress on interruption (Ctrl+C)
  - Incremental saves prevent data loss
  - Rate limit handling with exponential backoff
  - Progress tracking with tqdm
  - Detailed logging for debugging
  - Test mode for quick validation
- **Customization Documentation**: Complete guide for metadata customization
  - How to use generate_tags.py script
  - Manual tag editing instructions
  - Community contribution guidelines
  - Metadata best practices

#### Prompt Builder Performance
- **Lazy Data Loading**: Data now loads when dialog opens, not at app startup
  - Faster application startup (data loads on-demand)
  - Dynamic preset reloading - new presets appear immediately after saving
  - No restart required to see new custom presets
  - Improved responsiveness when opening Prompt Builder

### Changed

#### Prompt Builder (formerly Character Transformation Builder)
- **Renamed and Enhanced**: Character Transformation Builder → Prompt Builder
  - Updated name to reflect general-purpose prompt building capabilities
  - Emphasizes dual functionality: create prompts from scratch OR transform reference images
  - Updated UI labels, tooltips, and menu items throughout application
  - Button renamed to "Prompt Builder" with keyboard shortcut Alt+P

- **Tabbed Interface**: Converted from side panel to two-tab layout
  - **Builder Tab**: All prompt construction controls
  - **History Tab**: Dedicated view for saved prompts with detailed information
  - Better space utilization and clearer workflow separation

- **Enhanced History Features**:
  - Detailed view panel showing complete prompt and all settings
  - Full timestamp display (YYYY-MM-DD HH:MM:SS) instead of truncated format
  - Click to view details, double-click to load into builder
  - Visual separation between history list and detail view
  - "Clear All History" option with confirmation dialog

- **Improved Exclusion Field**:
  - Changed from dropdown to multi-line text edit for better flexibility
  - Automatically prepends "no" to each comma-separated item
  - Example: entering "text, watermark, background" → "no text, no watermark, no background"
  - Smart handling avoids duplicate "no" prefixes
  - Clear placeholder instructions explain the auto-processing behavior

- **Export/Import Functionality**:
  - **Export Current**: Save current prompt configuration to JSON file
  - **Export All History**: Export complete history with metadata
  - **Smart Import**: Automatically detects file type:
    - Single prompt files → load directly to builder
    - Full history exports → choose to import all or load most recent
  - Facilitates prompt sharing and backup/restore workflows

- **Window Settings Persistence**:
  - Saves and restores window position and size using QSettings
  - Remembers active tab (Builder or History) between sessions
  - Persists on close, cancel, and accept actions
  - Seamless user experience across application restarts

### Technical
- Created new file: `gui/prompt_builder.py` (772 lines)
- Updated `gui/main_window.py` with new import and UI labels
- Removed old file: `gui/character_prompt_builder.py`
- History file renamed: `prompt_builder_history.json` (from `character_prompt_history.json`)
- Uses QSettings for window geometry persistence

## [0.24.0] - 2025-10-24

### Added

#### Google Imagen 3 Integration
- **Full Imagen 3 Support**: Complete integration with Google's Imagen 3 model
  - Multi-reference image support with flexible and strict modes
  - Advanced reference image handling with positioning and style options
  - Direct PIL Image integration with Google AI SDK for better compatibility
  - Google Cloud authentication support for Gemini image analysis
  - Improved provider UI with Imagen-specific controls
  - Enhanced combo box styles for better user experience

#### Layout Engine System (NEW!)
- **Complete Layout/Books Feature**: Professional layout system for creating photo books and documents
  - Core layout engine with starter templates
  - Advanced layout features (Phase 2 implementation)
  - Template management system (Phase 3 implementation)
  - Project save/open functionality for layout projects
  - Export presets for various output formats
  - Full GUI for layout design and editing

#### LTX-Video Integration (NEW!)
- **Local Video Generation**: Support for LTX-Video model running locally
  - LTX-Video deployment with GUI integration
  - Automatic fallback to Veo when LTX-Video not installed
  - Comprehensive implementation plan document
  - Seamless switching between local and cloud video generation

#### Enhanced Video Project Features
- **Advanced Scene Processing**:
  - Scene batching system for efficient multi-scene processing
  - Instrumental gap detection and intelligent handling
  - Video clip selection with timing synchronization
  - Frame extraction tab in reference library widget
  - Frame-accurate lyric timing with MIDI integration
  - Scene environment and marker support for better organization
  - Camera movement controls and prompt flow options
  - Section marker detection for structured video content
  - Improved scene prompt styling and image selection UI
  - Preserved instrumental sections by deferring scene splitting

- **Veo 3 Video Enhancements**:
  - Tempo BPM support in video prompt generation
  - Timing markers and BPM descriptor transformation
  - Rhythm prompting research integration for musical accuracy
  - First frame handling in video generation results
  - Video prompt generator with enhanced scene continuity
  - MIDI timing sync propagating to video clips
  - Veo 3.1 preview support with raw bytes response handling

#### Google Cloud Authentication
- **Enhanced Authentication Options**:
  - gcloud access token support for enterprise deployments
  - Background thread for non-blocking auth status checks
  - Refactored Google Cloud project ID handling
  - Vertex AI mode initialization for genai client
  - Improved auth state caching and validation

#### Logging and Debugging
- **Comprehensive Logging System**:
  - Detailed workspace UI initialization logging
  - Debug logging for video tab loading sequences
  - Full LLM conversation logging in scene batching
  - Enhanced log file collection and organization
  - Automatic log/project file copying on application exit

#### Documentation
- **Project Documentation**:
  - CONTRIBUTING.md with contribution guidelines
  - ImageAI installation guides for all platforms
  - Prompt style preservation documentation
  - LTX-Video implementation plan
  - Veo 3 tempo and rhythm prompting research notes

### Changed

- **LLM Integration Improvements**:
  - Enhanced response parsing with robust fallback mechanisms
  - Added max_tokens parameter support across providers
  - Improved timing field validation in LLM synchronization
  - Better error handling for malformed LLM responses

- **UI/UX Enhancements**:
  - Updated reference image combo box styles
  - Refined resolution detection in prompt validation
  - Improved splitter styling in scene table
  - Enhanced QWebEngineView initialization with fallback
  - Updated allowed commands in settings configuration

- **Video Processing Improvements**:
  - Refactored scene splitting to preserve instrumental sections
  - Moved batching logic to workspace_widget for better control
  - Enhanced scene processing algorithms for lyrics
  - Improved instrumental detection accuracy

- **Provider Updates**:
  - Veo integration now uses Veo 3.1 preview model
  - Handle raw bytes response format from Veo API
  - Refactored Gemini request to use PIL Image objects
  - Better resolution handling across all providers

### Fixed

- Fixed timing synchronization issues in video projects
- Resolved QWebEngineView initialization errors
- Corrected frame extraction and reference library integration
- Fixed instrumental scene preservation during splitting
- Improved error handling in Veo video generation

### Technical

- Refactored Google Cloud auth to run checks in background threads
- Enhanced video prompt generation system architecture
- Improved scene batching and processing pipeline
- Updated .gitignore patterns for better project organization

## [0.23.1] - 2025-10-24

### Added
- **Enhanced Video Tab Documentation**: Comprehensive documentation for video project features in README
  - Complete overview of video project capabilities
  - Detailed explanation of video rendering options (FFmpeg slideshow and Google Veo AI)
  - MIDI synchronization and karaoke feature documentation
  - Audio and timing control documentation

### Fixed
- **Veo Duration Enforcement**: Enforce 8-second duration limits for Veo 3.0/3.1 models
  - Automatic duration snapping to provider specifications
  - Improved prompt validation for duration constraints
- **FFmpeg Codec Warnings**: Suppress unnecessary FFmpeg and codec warnings in GUI and video playback
  - Cleaner console output during video generation and playback
  - Improved logging visibility for actual errors
- **Instrumental Scene Processing**: Improved batching and splitting of instrumental scenes
  - Better handling of music-only sections in video projects
  - Enhanced scene detection for complex audio structures

### Changed
- **Workspace UI Layout**: Refactored workspace UI with collapsible panels
  - More intuitive panel organization
  - Better space utilization in video project interface
  - Improved accessibility of advanced features
- **Google AI Integration**: Initialize genai client with Vertex AI mode support
  - Enhanced support for enterprise Google Cloud deployments

### Technical
- Updated LLM integration for video prompt enhancement
- Improved error handling for video generation operations
- Enhanced MIDI synchronization accuracy

## [0.23.0] - 2025-11-08

### Added
- **Veo 3.1 Support**: Added Google Veo 3.1 frames-to-video model to dropdown
  - New model `veo-3.1-generate-001` with support for start + end frame transitions
  - **Note**: Start and end frame transitions require Veo 3.1 - older Veo models only support single-frame animation
  - Set as default model with per-project persistence
  - Automatically saves/loads model selection when projects are opened
- **Enhanced Video Button Interactions**:
  - Created VideoButton widget with hover preview showing first frame thumbnail
  - Click video button to load first frame in lower preview panel
  - Double-click to regenerate video
  - Right-click menu with Play Video, Regenerate Video, and Clear Video options
  - Hover preview shows 200x200px thumbnail (consistent with frame buttons)
- **Image Viewer Dialog**: Simple full-screen dialog for viewing video first frames
  - Clean interface with ESC key to close
  - Automatic image scaling to fit window
  - Responsive resizing

### Changed
- **Storyboard Table Improvements**:
  - Disabled autoscroll behavior when mouse hovers over bottom row
  - Prevents unwanted scrolling during interaction
- **Video Button Tooltips**: Enhanced tooltips showing available actions and keyboard shortcuts
- **Frame Button Integration**: Start and end frame buttons now open full-size image viewer on click

### Fixed
- **Video Button Click Error**: Fixed missing `ImageViewerDialog` module preventing video button clicks
- **Veo 3.0 Compatibility**: Fixed start frame parameter naming for backward compatibility
  - Now checks both 'start_frame' (Veo 3.1) and 'seed_image' (Veo 3.0) parameters
  - Ensures Veo 3.0 projects continue working with proper start frame support

### Technical
- Created `gui/video/video_button.py` - Specialized button widget for video interactions
- Created `gui/video/image_viewer_dialog.py` - Simple image viewing dialog
- Updated video button implementation in `gui/video/workspace_widget.py` with signal-based architecture
- Added hover preview system reusing FramePreviewPopup from FrameButton

## [0.22.0] - 2025-11-07

### Added
- **Video Project Workflow Wizard**: New step-by-step wizard for creating video projects
  - Interactive guide through project setup and configuration
  - Streamlined workflow for new users
  - Context-aware help and tooltips
- **Veo 3 Music Synchronization**: Advanced music integration for AI-generated videos
  - MIDI-based timing alignment with Veo 3 video generation
  - Musical structure detection for scene transitions
  - Beat/measure synchronization support
  - Audio track integration with volume and fade controls
- **Enhanced Video Project Management**:
  - Automatic video copying to project directory for organization
  - Improved project directory structure and file management
  - Refactored project path handling for consistency
- **Batch Video Prompt Enhancement**:
  - Process multiple video prompts simultaneously
  - Support for multiple LLM providers (OpenAI, Claude, Gemini)
  - Improved prompt parsing and validation
  - Better error handling for batch operations
- **MIDI Synchronization Design**:
  - Comprehensive MIDI event extraction and timing
  - Lyric-to-video scene synchronization
  - Advanced timing controls with adjustable snap strength
  - Support for complex musical structures (verse, chorus, bridge)

### Changed
- **Video Provider Improvements**:
  - Updated Veo client with enhanced authentication
  - Improved prompt handling and validation
  - Better error messages and logging
  - Normalized provider string comparisons to lowercase
- **LLM Integration**:
  - Centralized LLM provider and model definitions
  - Better support for Anthropic Claude models
  - Improved batch prompt parsing across providers
- **UI Enhancements**:
  - Prevented unwanted selection signals during history row insertion
  - Added MIME type detection for better file handling
  - Improved Gemini API support and error handling

### Fixed
- **Video Generation**:
  - Fixed authentication issues with Veo-3 video downloads
  - Enhanced logging for video generation operations
  - Improved error handling in video workflow
- **History Management**:
  - Fixed selection issues when inserting history rows
  - Improved history tracking and restoration

### Notes
- Video project features continue to evolve with active development
- Veo 3 integration provides foundation for advanced music-synced video generation
- Enhanced batch processing capabilities improve workflow efficiency

## [0.20.1] - 2025-11-06

### Fixed
- **Video Tab Image Generation**: Fixed critical API key retrieval issue preventing image generation in video projects
  - Refactored video generation to use fresh ConfigManager instance like image tab
  - Bypassed provider cache to ensure proper client initialization with `use_cache=False` parameter
  - Now calls providers directly instead of through ImageGenerator wrapper
  - Fixed Scene.images storage to use ImageVariant objects instead of raw Path objects
  - Fixed error handler indentation issue in workspace_widget.py
  - Successfully restored corrupted project file from backup

### Notes
- Video generation is not fully functional but still in active development
- Some advanced video features remain incomplete

## [0.20.0] - 2025-09-29

### Added
- **Use Current Image Feature**: New functionality to use the currently displayed image as reference
- **Enhanced Shortcut Visibility**: Improved keyboard shortcut hints and display
- **History Widget Standardization**: All dialogs now use unified DialogHistoryWidget for consistent history management
- **History Migration Tool**: Script to migrate old JSON history files to new format (`migrate_history.py`)
- **History Double-Click Restore**: Double-clicking history items now restores the full context without creating duplicates
- **Midjourney Provider**: New provider with embedded web interface for manual Midjourney image generation
  - Automatically builds and copies slash commands to clipboard
  - Opens embedded web browser (or external browser as fallback)
  - Supports all Midjourney parameters (model versions, stylize, chaos, weird, etc.)
- **Midjourney Download Watcher**: Intelligent system to automatically detect and associate downloaded Midjourney images
  - Monitors Downloads folder for new images when enabled
  - Smart confidence scoring based on timing, filename patterns, and session tracking
  - Auto-accepts high-confidence matches (configurable threshold)
  - Shows confirmation dialog for medium/low confidence matches with image preview
  - Tracks multiple concurrent Midjourney sessions
  - Automatically saves images to output directory with proper metadata

### Changed
- **Resolution Handling Improvements**:
  - Improved Gemini resolution handling and aspect ratio logic
  - Scale Google image resolutions to max 1024px proportionally
  - Add robust resolution handling and UI improvements
- **Button Layout Reorganization**:
  - Renamed "Reference Image" button to "Ask About Image" for clarity
  - Moved "Enhance" button next to "Generate Prompts" for better workflow grouping
  - Improved button naming consistency across the interface
- **Dialog History Improvements**:
  - Enhanced Prompt, Ask About Image, and Ask About Prompt dialogs now use DialogHistoryWidget
  - History items restore both input and output when double-clicked
  - Added status console output showing restored history details
  - Fixed platform-specific path handling for Windows/Linux/macOS

### Added
- **Midjourney Auto-Import Downloaded Images**:
  - Automatically imports downloaded Midjourney images when dialog closes
  - Matches images by prompt keywords in filename (no time limit needed)
  - Manual import button also available for on-demand imports
  - Creates proper metadata files with prompt, command, and provider info
  - Auto-refreshes history after import

### Fixed
- **Midjourney Login and Web Interface**:
  - Fixed infinite recursion loop when clicking login button
  - Fixed OAuth authentication flow getting interrupted by premature reloads
  - Fixed session cookies not persisting across dialog instances (added shared persistent QWebEngineProfile)
  - Fixed keyboard input not working in embedded web view (added proper focus policies)
  - Fixed incorrect command format showing Discord `/imagine prompt:` prefix in web UI
  - Fixed download button not working (added proper download request handler with state tracking)
- **History Tab Issues**:
  - Fixed history not loading in Generate Prompts dialog
  - Fixed DialogHistoryWidget using incorrect Linux paths on Windows
  - Fixed double-click creating duplicate history entries
  - Fixed attribute errors in Enhanced Prompt and Reference Image dialogs

## [0.19.1] - 2025-09-22

### 🐛 Fixed
- **History Tab Issues**:
  - Fixed prompt not restoring when clicking history items - corrected data retrieval from table's UserRole storage
  - Fixed history not refreshing when switching tabs - added automatic refresh on tab change
  - Fixed Unicode characters in prompts not displaying - added `ensure_ascii=False` to JSON serialization
  - Fixed thumbnails not displaying - simplified delegate data access and stored image path directly in cell

### ✨ Added
- **History Tab Enhancements**:
  - Implemented thumbnail caching system with LRU eviction (200 image cache)
  - Added custom QStyledItemDelegate for owner-draw thumbnail rendering
  - Improved performance with cached 64×64 pixel thumbnails
  - Added single-click prompt restoration from history items

### 🎨 UI Improvements
- **Image Settings Layout**:
  - Reorganized layout - moved quality selector next to aspect ratio and social sizes
  - Reference image settings converted to collapsible flyout panel
  - Made Reference Image flyout text consistent with other flyouts (removed bold)
  - Reduced keyboard shortcut hint font size from 11px to 9px for better visual balance
  - Fixed image redraw when panels expand/collapse

### ⚡ Performance
- **Startup Improvements**:
  - Added loading progress display showing "Loading image metadata... (n/total)"
  - Progress updates every 10 images for better user feedback
  - Cost display now rounds to cents ($0.03 instead of $0.0300)

## [0.19.0] - 2025-09-20

### ✅ Added Features
- 🎨 **Reference Image Analysis Dialog** (`gui/reference_image_dialog.py` - 742 lines)
  - Upload and analyze images to generate detailed descriptions
  - Customizable analysis prompts
  - Option to copy descriptions directly to main prompt
  - Full LLM integration with all providers

- 📚 **Reusable History Widget** (`gui/history_widget.py` - 259 lines)
  - Persistent history saved to disk
  - Export history to JSON
  - Search and filter capabilities
  - Double-click to reload previous conversations

- ✨ **Enhanced Ask Dialog**: Complete redesign with new features
  - "Ask AI Anything" mode - works without a prompt for general questions
  - Editable prompt field with clear Edit/Save/Reset controls
  - Continuous conversation mode with context retention
  - Conversation history with detail view
  - Different quick questions based on context
  - Keyboard shortcuts (Ctrl+E for edit mode)

- 🎯 **Dialog Improvements**: Major enhancements across all LLM dialogs
  - Added Ctrl+Enter shortcut to all dialogs for quick submission
  - Removed max token settings - let models decide response length
  - Added status console history with visual separators
  - Tab-based interfaces with History tabs

### 🐛 Fixed
- **Google Provider**:
  - Fixed 1:1 aspect ratio handling - no longer adds dimensions to prompt for square images
  - **Canvas Centering Fix**: When reference image aspect ratio doesn't match requested ratio, now creates a transparent canvas with the target aspect ratio and centers the reference image within it. This forces Gemini to generate images with the correct aspect ratio instead of following the reference image's aspect ratio
- **Prompt Generation Dialog**: Now starts on Generate tab instead of History
- **Dialog Settings Persistence**: Fixed reasoning/verbosity settings not being saved
- **History Tab**:
  - Fixed incorrect sorting and now shows full prompts
  - Added 60x60 pixel image thumbnails for visual reference
- **Main Window**: Fixed auto-insertion of dimensions for Google square images

### 🔧 Changed
- **UI Layout**: Reordered AI buttons: Generate Prompts → Reference Image → Enhance → Ask
- **Ask Dialog Access**: Can now open with empty prompt for general AI assistance
- **Prompt Editing**: Added explicit edit mode with visual feedback
- **Quick Questions**: Dynamic questions that change based on context
- **Status Consoles**: Enhanced with persistent history and better formatting
- **Social Media Sizes**: Added label display showing selected platform and type

### 📁 File Reorganization
- Moved `Notes/Development.md` → `Plans/Development.md`

### 📊 Statistics
- **14 files changed**
- **2058 insertions(+)**, **764 deletions(-)**
- **2 new files created**
- **Net gain: ~1294 lines**

## [0.18.2] - 2025-09-18

### Changed
- **Google Provider Resolution Handling**: Improved resolution scaling for Gemini API
  - Now correctly scales resolutions proportionally when either dimension exceeds 1024px
  - Maintains aspect ratio when scaling down for API compatibility
  - Automatically scales back up to requested dimensions after generation
  - Added comprehensive logging of resolution transformations

### Fixed
- **Resolution Scaling Logic**: Fixed issue where only width was checked for >1024px threshold
  - Now properly checks both width and height dimensions
  - Ensures consistent scaling regardless of orientation (portrait/landscape)

## [0.18.1] - 2025-09-18

### Fixed
- **Google Provider Resolution Bug**: Fixed issue where images with max dimension exactly 1024px (e.g., 1024×576) were not being post-processed to match requested dimensions
  - Now correctly stores target dimensions for all requests
  - Post-processes any Gemini output that doesn't match requested size
  - Ensures consistent aspect ratio handling regardless of scale factor

## [0.18.0] - 2025-09-17

### Changed
- **Google Provider Resolution Handling**: Enhanced to proportionally scale image resolutions to max 1024px
  - Automatically scales down larger resolutions for Gemini API compatibility
  - Scales back up to original requested dimensions after generation
  - Maintains aspect ratio throughout the process

## [0.17.0] - 2025-09-17

### Added
- **AI-Powered Upscaling** (Local and Free)
  - Integrated Real-ESRGAN for high-quality image upscaling
  - Support for multiple upscaling models (RealESRGAN_x4plus, RealESRGAN_x4plus_anime_6B, etc.)
  - Automatic model download and management
  - Works with images of any size - no provider limitations
  - Seamless integration with generation workflow
  - Upscaling indicator shows when dimensions exceed provider limits
- **Enhanced Prompt Tools**
  - Improved prompt enhancement dialog with better LLM integration
  - Enhanced prompt question dialog with status console
  - Better error handling and fallback mechanisms
  - Comprehensive logging of all LLM interactions
- **Improved Search Functionality**
  - Enhanced find dialog with better text highlighting
  - Proper case-sensitive and whole-word search support
  - Keyboard shortcuts (Ctrl+F, F3, Shift+F3)
- **Help Tab Improvements**
  - Better navigation with screenshot gallery
  - Improved markdown rendering
  - Fixed back/forward navigation between documents
- **Image Cropping Dialog**
  - New image crop functionality
  - Support for social media sizes
  - Visual preview of crop area
- **Discord Integration**
  - Added Discord server information
  - Community support links

### Changed
- Improved settings widgets with better organization
- Enhanced status console logging across all dialogs
- Better error messages and user feedback
- Updated documentation with reference images

### Fixed
- Fixed AI upscaling dependencies and runtime installation
- Improved LLM response parsing with robust JSON extraction
- Better handling of empty LLM responses
- Fixed various UI consistency issues

## [0.16.2] - 2025-09-16

### Fixed
- **Google Gemini Aspect Ratio Support** (Complete Implementation)
  - For non-1:1 aspect ratios, dimensions are now properly sent in parentheses (e.g., "(1024x576)") per CLAUDE.md spec
  - When dimensions exceed 1024px, they are automatically scaled down proportionally for Gemini
  - After generation, images are automatically upscaled back to the target resolution
  - Added comprehensive logging for all resolution operations
- **Aspect Ratio Calculation Logic**
  - Fixed recursion prevention that was blocking height recalculation when aspect ratio changed
  - Width/height spinners now properly update when switching between aspect ratios
  - Added `force` parameter to ensure recalculation happens during aspect ratio changes
- **Upscaling Visibility Detection**
  - Added detailed logging for upscaling widget visibility changes
  - Logs now show aspect ratio, target dimensions, provider limits, and visibility decisions
  - Each dimension check is logged separately for debugging

### Added
- **Smart Gemini Scaling**
  - Automatic scaling: If width or height > 1024, scales proportionally so max = 1024
  - Example: 2048×1152 → 1024×576 sent to Gemini → 2048×1152 after upscaling
  - Preserves aspect ratio during scaling operations
- **Enhanced Logging**
  - "Scaling down for Gemini: 2048x1152 -> 1024x576 (factor: 0.500)"
  - "Sending to Gemini with aspect ratio 16:9: prompt ends with '(1024x576)'"
  - "Upscaling Gemini output back to target: 2048x1152"
  - Logs for square images: "Sending to Gemini with square aspect (1:1): 1024x1024"
- **Dimension Event Tracking**
  - WIDTH/HEIGHT SPINBOX VALUE CHANGED events logged
  - ASPECT RATIO CHANGED events with old/new values
  - Complete upscaling visibility check logs with separators
- **Comprehensive API Request Logging**
  - All requests to Google Gemini API now logged with full prompt and parameters
  - All requests to OpenAI DALL·E API logged with model, prompt, size, quality, style
  - Complete request/response logging for all LLM conversations already in place
- **Image Save Status Enhancement**
  - Console now shows dimensions when saving: "Saved 1024×768 image to: filename.png"
  - Provides immediate visual confirmation of output resolution

### Changed
- Resolution selector now forces recalculation when aspect ratio changes
- Width/height change handlers properly update the opposite dimension
- Improved signal connection to use lambda functions for proper parameter passing

## [0.16.1] - 2025-09-16

### Fixed
- **Resolution and Aspect Ratio System** (Complete Refactor)
  - Width/Height spinners now properly update proportionally when aspect ratio is selected
  - When entering width, height automatically calculates based on aspect ratio (and vice versa)
  - Upscaling selector now properly shows when EITHER dimension exceeds provider maximum:
    - Google: > 1024 pixels
    - OpenAI: > 1792 pixels
    - Stability: > 1536 pixels
  - Fixed initialization order - aspect ratio is now set before dimensions are calculated
  - Fixed missing `valueChanged` signal connections that prevented upscaling from triggering
- **Dimension Handling**
  - Added proper dimension prompting to Google provider (e.g., "1024x576 resolution, 16:9 aspect ratio composition")
  - Fixed cropping logic - only crops when explicitly in aspect ratio mode
  - Added `crop_to_aspect` parameter to control when cropping should occur
- **UI Improvements**
  - Resolution combo box moved below width/height spinners for better flow
  - Added "Reset" button to set dimensions to provider maximum for current aspect ratio
  - Persistent settings - aspect ratio and dimensions saved/restored between sessions
  - Upscaling settings now persist across sessions (saved in config)
- **Video Project Tab**
  - Fixed `AttributeError: 'dict' object has no attribute 'get_api_key'` in workspace widget
  - Config is now properly accessed as dictionary

### Changed
- Width/Height spinners no longer use "Auto" - they always show calculated values
- When typing in one dimension field, the other immediately updates proportionally
- Clearer upscaling messages showing provider maximum capabilities

## [0.16.0] - 2025-09-15

### Fixed
- **Find Dialog**
  - Fixed `QTextCursor.FindFlag` error in PySide6 by using `QTextDocument.FindFlag`
  - Find dialog now starts with clean state (empty search, disabled buttons)
  - Search text cleared on close for fresh start next time
  - Fixed button enable/disable state management
  - Proper case-sensitive and whole-word search support
- **Help Viewer Navigation**
  - Fixed back button being disabled when first navigating to Changelog
  - Now properly adds README to history before navigating away
  - Back/Forward buttons correctly reload markdown files when navigating between documents
- **Qt Warning Suppression**
  - Suppressed benign "Unable to open monitor interface" errors when displays are off
  - Filtered out window geometry warnings during resize
  - Added custom Qt message handler for cleaner console output

### Changed
- **Requirements.txt**
  - AI upscaling modules (torch, torchvision, etc.) now commented out
  - These are installed at runtime via GUI when needed
  - Reduces initial installation size significantly

## [0.15.1] - 2025-09-14

### Added
- **Advanced Reference Image Controls** (Google Gemini)
  - Style dropdown: Natural blend, Blurred edges, In circle, In frame, As background, etc.
  - Position dropdown: Auto, Left, Center, Right, Top, Bottom, corners
  - Auto-insert instructions into prompt based on selections
  - Preview of text that will be inserted
  - Resolution info automatically added when available
  - Settings persist across sessions
- **Improved Reference Image Workflow**
  - Instructions automatically prepended to prompt
  - Visual preview shows what will be inserted
  - Natural language instructions that Gemini understands
  - Tips displayed to help users

### Changed
- Reference image preview now shows alongside control options
- Console shows auto-inserted instructions in purple

## [0.15.0] - 2025-09-14

### Added
- **Reference Image Support** (Google Gemini)
  - Select a starting image to guide generation
  - Visual preview thumbnail in Image Settings panel
  - Enable/disable checkbox for quick toggling
  - Clear button to remove reference image
  - Automatic save/restore from settings
  - Provider detection (currently Google Gemini only)
- **Enhanced Find Dialog**
  - Fixed text highlighting to preserve original colors
  - Yellow highlight for current match
  - Orange highlight for other matches
  - Ctrl+F tip displayed above prompt box
  - F3/Shift+F3 for next/previous navigation

### Changed
- **Compact UI Layout**
  - All prompt buttons now on single row for space efficiency
  - Shortened button labels (Enhance, Ask, Save, Copy)
  - Generate button moved inline with prompt tools
  - Improved button spacing and organization

### Fixed
- Find dialog no longer causes black-on-black text
- Text color preservation when clearing search highlights
- Proper background-only highlight clearing

## [0.14.0] - 2025-09-14

### Added
- **Real-ESRGAN AI Upscaling Integration**
  - State-of-the-art AI upscaling support with Real-ESRGAN
  - Automatic NVIDIA GPU detection (CUDA acceleration for RTX cards)
  - Smart upscaling when target resolution exceeds provider limits
  - Multiple upscaling methods: AI, Lanczos, Stability API, or none
- **GUI Installation System**
  - One-click installation directly from the upscaling widget
  - Progress tracking with real-time output and elapsed time
  - Automatic PyTorch version selection (CUDA vs CPU)
  - Compatible version pinning to avoid dependency conflicts
  - Automatic requirements.txt updates with GPU info
  - System tray notifications on completion
- **Installation Features**
  - Detects RTX 4090 and other NVIDIA GPUs automatically
  - Installs CUDA-accelerated PyTorch for GPU users
  - CPU-only fallback for systems without NVIDIA GPUs
  - Time estimates: ~30 seconds (cached) to 3-5 minutes (fresh)
  - Disk space: ~7GB (mostly PyTorch)

## [0.13.1] - 2025-09-14

### Added
- **Full GPT-5 Support**
  - Fixed model name to use `gpt-5-chat-latest`
  - Correctly uses `max_completion_tokens` parameter (not `max_output_tokens`)
  - Added reasoning effort controls (low/medium/high) for GPT-5
  - Added verbosity controls (low/medium/high) for GPT-5
- **Enhanced Prompt Question Dialog**
  - User-adjustable temperature and max tokens controls
  - GPT-5-specific parameters auto-show when GPT-5 selected
  - Session persistence saves all settings including GPT-5 params
  - Improved empty response handling with fallback messages
  - Better console window expansion with splitters

### Changed
- **Video Tab Updates** - Same GPT-5 fixes applied to video prompt enhancement

## [0.13.0] - 2025-09-13

### Added
- **Reorganized Settings Tab** - All provider API keys now visible simultaneously
  - Dedicated sections for Image Providers, API Keys, and Google Cloud Auth
  - Scrollable interface for better organization on smaller screens
  - Single "Save & Test" button saves all keys and tests current provider
- **LLM Logging Option** - New checkbox in settings to enable LLM interaction logging
  - Logs all LLM prompts and responses when enabled
  - Useful for debugging prompt enhancement issues
- **Width/Height Specification** - Custom width/height input when using aspect ratios
  - Target Width and Target Height spinboxes in resolution selector
  - Works alongside aspect ratio selection for finer control
  - Google provider uses dimensions to add resolution hints to prompts

### Changed
- **Full Prompt Display** - Prompts no longer truncated in console and logs
  - Complete prompts shown in status window
  - Full prompt text logged for debugging
- **Settings Layout** - Improved organization with grouped sections
  - All API keys visible at once (no provider switching needed)
  - Better visual hierarchy with QGroupBox sections
  - Consistent layout across all providers

### Fixed
- **Empty Window Popup** - Fixed parent widget issues causing empty window on startup
  - All QWidget and QLineEdit instances now have proper parents
  - No more floating windows during initialization
- **Prompt Enhancement Errors** - Fixed NoneType errors in enhancement
  - Better error handling when LLM returns None
  - Proper fallback when enhancement fails
- **API Key Loading** - Fixed backward compatibility with old config format
  - Supports loading from multiple config key locations
  - Preserves existing API keys during migration
- **Auto-crop Algorithm** - Fixed logic errors in border detection
  - Algorithm now properly identifies uniform borders
  - Currently disabled pending further testing

## [0.12.0] - 2025-09-13

### Added
- **Social Media Sizes Dialog** - New dialog for quick access to platform-specific image dimensions
  - Comprehensive list of sizes for Instagram, Twitter/X, Facebook, LinkedIn, YouTube, TikTok
  - One-click application of social media dimensions to image generation
  - Searchable and categorized by platform
  - "Social Sizes..." button next to resolution selector for easy access
- **Comprehensive Keyboard Shortcuts** - Full keyboard accessibility
  - Alt+key mnemonics for all buttons (Alt+G to Generate, Alt+S to Save, etc.)
  - Ctrl+Enter to generate from anywhere, even while typing in prompt field
  - Ctrl+S to save image, Ctrl+Shift+C to copy to clipboard
  - F1 for instant help access
  - All shortcuts shown in button tooltips
- **Protobuf v5+ Compatibility** - Fixed AttributeError with MessageFactory.GetPrototype
  - Added runtime compatibility patch for protobuf v5 changes
  - Suppresses initialization errors during startup
  - Allows installation with latest protobuf versions
  - No more version conflicts with other packages

### Changed
- **Provider Improvements**
  - Google Gemini (Nano Banana) now supports aspect ratios via prompt specification
  - Resolution and aspect ratio settings are preserved when switching providers
  - No more forced 1:1 aspect ratio for Google - all ratios now work
- **UI Improvements**
  - Fixed status console auto-resizing - now stays at user-set size
  - Removed white lines between console messages for cleaner output
  - Console starts at fixed 100px height, resizable via splitter only
- **Code Organization**
  - Added comprehensive code map documentation at `Docs/CodeMap.md`
  - Created code map generator agent for maintaining navigation
  - Updated CLAUDE.md with modularized structure information

## [0.11.0] - 2025-09-13

### Added
- **Global LLM Provider System** - Unified LLM provider selection across Image and Video tabs
  - Support for OpenAI (GPT-5), Claude, Gemini, Ollama, and LM Studio
  - Automatic model detection and population per provider
  - Bidirectional syncing between Image and Video tabs
  - Persistent LLM provider settings across sessions
- **Prompt Enhancement** - One-click prompt improvement using selected LLM
  - Works on both Image and Video tabs
  - Shows original and enhanced prompts side-by-side
  - Integrated with the new console output for progress tracking
- **Console Output Window** - New terminal-style status console
  - Color-coded messages (green for success, red for errors, blue for progress)
  - Timestamped entries for all operations
  - Visual separators between operations
  - Resizable with vertical splitter
  - Shows LLM interactions and provider communications

### Changed
- **UI Improvements**
  - Added status bar for real-time feedback
  - Startup progress messages
  - Lazy loading for Video tab (faster startup)
  - Improved layout with LLM provider at top of tabs

## [0.10.5] - 2025-09-13

### Added
- **Visual Continuity Features** - New optional features for maintaining consistency across video scenes
  - Provider-specific continuity techniques (Gemini iterative refinement, OpenAI reference IDs, Claude style guides)
  - Checkbox controls to enable/disable continuity and enhanced storyboard generation
  - Automatic aspect ratio hints for Gemini provider
  - Project-level continuity tracking for multi-scene consistency
- **Improved Lyric Enhancement** - Smart detection and processing of lyric lines vs. regular text
  - Lyric-specific prompts create detailed visual scene descriptions
  - Fallback generation ensures all scenes get visual prompts even with empty LLM responses
  - Better handling of short text fragments from song lyrics

### Changed
- **UI Improvements** - New continuity control checkboxes with informative tooltips
- **GPT-5 Confirmed Working** - Full integration tested with OpenAI's GPT-5 model
  - Successful time synchronization using Strict Lyric Timing Contract v1.0
  - Robust fallback handling for prompt enhancement

## [0.10.4] - 2025-09-12

### Added
- **Strict Lyric Timing Contract v1.0** - Implemented standardized format for GPT-5 lyric synchronization
  - No fragmentation - one-to-one mapping between lyrics and timing entries
  - Consistent millisecond integer format
  - Order preservation without reordering
- **Multi-Format LLM Response Handling** - Smart parsing for various GPT-5 response formats
  - Handles `startMs`/`endMs`, `start`/`end` in seconds, and mixed formats
  - Intelligent fragment merging for karaoke-style timing
  - Automatic detection of Strict Contract v1.0 format
- **Gemini Response Optimization** - Adjusted prompts to avoid response size limits
  - Line-level timing for longer songs (>20 lines)
  - Emphasis on including all lyrics in response

### Fixed
- **Critical Scene Table Update Bug** - Resolved indentation issue preventing UI updates after storyboard generation
- **Enhanced Settings Persistence** - All video tab settings now properly saved
  - LLM provider and model selection
  - Image provider and model selection
  - Variants, Ken Burns, transitions, captions settings

## [0.10.3] - 2025-09-12

### Added
- **Custom Aspect Ratio Input** - New manual input field for entering custom aspect ratios
  - Supports ratio format (e.g., "16:10") and decimal format (e.g., "1.6")
- **Smart Mode Switching** - Clear visual indicators showing whether aspect ratio or resolution is controlling dimensions
- **Improved UI Feedback**
  - Green badge for aspect ratio mode, blue badge for resolution mode
  - Auto mode in resolution selector calculates from aspect ratio
  - Selecting a manual resolution automatically clears aspect ratio selection
- **Provider-Aware Calculations** - Resolution automatically calculated based on provider capabilities (DALL·E, Gemini, Stability)

## [0.10.2] - 2025-09-12

### Added
- **Project Browser** - New dialog for easy project management with double-click to open
- **Auto-reload** - Last opened project automatically loads on startup (configurable)
- **MIDI Support** - Fixed MIDI import errors by adding setuptools dependency
- **Enhanced Logging** - Comprehensive error logging with automatic log/project file copying on exit

### Changed
- **UI Improvements**
  - Renamed "Generate" tab to "Image" for clarity
  - Moved Templates tab next to Image tab for better workflow
  - Made Video Project header more compact
  - Added development notice to Video tab

### Fixed
- **Project save/load** - Fixed not preserving lyrics and settings
- **`timing_combo` AttributeError** - Fixed error on project load
- **Error logging** - Added proper error logging for all dialog messages

## [0.10.1] - 2025-09-11

### Changed
- Cleaned up development notices from documentation
- Updated video feature status from "Coming Soon" to "Planned" for Veo integration
- Enhanced README documentation with comprehensive video feature details
- Added comprehensive pricing comparison table with free tier details

### Fixed
- Version number properly incremented to reflect stable UI implementation
- Google Gemini aspect ratio handling - now correctly indicates only square (1:1) images are supported
- Disabled aspect ratio selector for Google provider with explanatory tooltip
- Updated provider code to add aspect ratio hints to prompts for Google (best effort)

### Removed
- Removed Imagen 3/4 models from UI - these require Vertex AI access, not available through Gemini API
- Note: Imagen models (imagen-3.0-generate-002, imagen-4.0-generate-001) require Google Cloud Vertex AI, not the standard Gemini API used by ImageAI

### Known Limitations
- Google Gemini (Nano Banana) only generates square images regardless of aspect ratio settings

## [0.10.0] - 2025-09-11

### Added
- **Complete Video Pipeline** - Full implementation of text-to-video generation workflow
- **Video Project Feature** - New tab for creating AI-powered videos from text/lyrics
  - Project management system with save/load functionality
  - Multiple input formats: timestamped lyrics, structured text, plain text
  - Automatic scene generation with intelligent timing allocation
  - AI-powered prompt enhancement using multiple LLM providers (OpenAI, Claude, Gemini, Ollama)
  - Audio track support with volume/fade controls (files linked, not copied)
  - Storyboard interface for scene management
  - Export options for both local slideshow and Gemini Veo (prepared for implementation)
- **Tab Icons** - Added visual icons to all tabs for better UI navigation
  - 🎨 Generate, 🎬 Video, 📝 Templates, ⚙️ Settings, ❓ Help, 📜 History
- **Workspace and History Tabs** - Dual-tab interface for editing and version control
- **Event Sourcing** - Complete project history with time-travel restoration
- **LLM Integration** - Multi-provider prompt enhancement (GPT-5, Claude, Gemini)
- **Scene Management** - Interactive storyboard with timing controls
- **Image Generation** - Batch generation with caching and thumbnails
- **FFmpeg Rendering** - Slideshow video with Ken Burns effects and transitions
- **Version Control** - Restore projects to any point in history
- **Audio Support** - Audio track integration with sync options
- **Video Dependencies** - Added new requirements for video features:
  - Jinja2 for template processing
  - moviepy for video assembly
  - litellm for unified LLM provider interface
  - anthropic for Claude API support

### Changed
- Improved tab visual design with icons for better user experience
- Updated project structure to support modular video features

### Technical
- Created comprehensive video module architecture (`core/video/`, `gui/video/`)
- Implemented data models for video projects with full serialization
- Added template system for prompt generation
- Built foundation for FFmpeg slideshow and Veo API integration

### Implementation Status
- Video UI and project management fully implemented
- Scene generation and LLM enhancement operational
- FFmpeg slideshow rendering prepared
- Veo API integration planned for future release

## [0.9.4] - 2025-09-11

### Added
- **Local Stable Diffusion Provider** - Run AI models locally without API keys
  - Automatic model detection from Hugging Face cache
  - Support for SD XL, SD 2.1, SD 1.5 models
  - GPU acceleration with CUDA support
  - Model browser and downloader UI
  - Popular model recommendations with descriptions
  - Progress tracking for model downloads
  - Automatic dependency installation
- **Enhanced Model Management**
  - Cached model detection (~/.cache/huggingface)
  - One-click model installation
  - Size indicators for downloads (1-7GB typical)
  - Support for custom Hugging Face models
  - Input validation ensures only valid formats are accepted
  - Custom button with visual indicator when active
- **Resolution/Aspect Ratio Mode Indicator** - Clear visual feedback showing which control is active
  - Green badge with "Using Aspect Ratio" when AR controls dimensions
  - Blue badge with "Using Resolution" when manual resolution is selected
  - Info text shows current mode and calculated values

### Changed
- **Enhanced Aspect Ratio Selector** - Improved interaction between aspect ratio and resolution controls
  - Selecting an aspect ratio automatically switches resolution to "Auto (from AR)" mode
  - Selecting a manual resolution automatically deselects all aspect ratio buttons
  - Resolution selector shows calculated resolution when in auto mode
- **Smart Resolution Calculation** - Provider-aware resolution calculation from aspect ratios
  - DALL·E 3: Maps to supported sizes (1024×1024, 1792×1024, 1024×1792)
  - Google Gemini: Maintains square (1:1) limitation
  - Stability AI: Maps to optimal SDXL resolutions

### Fixed
- Generation parameters now correctly send either aspect ratio OR resolution, not both
- Resolution selector properly updates when aspect ratio changes
- Clear visual feedback prevents confusion about which setting is controlling dimensions

## [0.9.3] - 2025-09-11

### Added
- Configuration migration script (`migrate_config.py`) for updating old config formats
- API key security script (`secure_keys.py`) for Windows Credential Manager integration
- Utility scripts documentation in README

### Changed
- Removed legacy `api_key` field from config.json root level
- Fixed incorrect `keys.<provider>` structure in configuration
- All API keys now properly stored under `providers.<provider>.api_key`
- Config structure cleaned up for consistency

### Security
- API keys can now be encrypted using Windows Credential Manager
- Automatic keyring storage attempted when available
- Fallback to config.json only when keyring unavailable

## [0.9.2] - 2025-09-08

### Security
- Added secure API key storage using system keyring (optional)
- Implemented path traversal validation for file operations
- Added rate limiting for API calls (configurable per provider)

### Improved
- Google Cloud auth state now persists between sessions
- Settings tab shows cached auth status immediately on load
- Fixed "Check Status" button functionality
- Lazy initialization for Google Cloud provider
- Replaced generic Exception catches with specific exception types
- Improved error handling throughout the codebase
- Better subprocess exception handling

## [0.9.1] - 2025-09-08

### Added
- Project Save/Load functionality with full UI state preservation
- Auto-reload last displayed image at startup
- Enhanced project files (.imgai) containing image and all settings
- File menu with project management options
- Google Cloud authentication support
- Template UI with better error handling

### Improved
- Session persistence across application restarts
- Track last displayed image whether generated or loaded from history
- Fixed various UI bugs

## [0.9.0] - 2025-09-07

### Added
- Comprehensive UI state persistence - all settings saved between sessions
- Enhanced history display with detailed table (date, time, provider, model, resolution, cost)
- Automatic cost tracking and display for all generations
- Settings Tab with comprehensive application preferences
- Template Tab with community template access
- Enhanced Image Settings panel with aspect ratio and resolution selectors
- Template preview and generation capabilities
- Smart placeholder substitution in templates
- Interactive Help tab with embedded documentation
- Advanced settings for Local SD (steps, guidance scale)

### Improved
- Fixed quality radio button and prompt rewriting checkbox persistence
- All UI elements now properly save and restore their state
- Refactored code architecture with modular provider system
- Enhanced metadata sidecar files with complete generation details
- Improved cross-platform compatibility

### Ready for Integration
- Stability AI provider implementation

## [0.8.0] - 2025-09-07

### Added
- Version metadata tags (__version__, __author__, __email__, __license__, __copyright__)
- Display version in GUI title bar as "ImageAI v0.8.0"
- Enhanced CLI --version output with copyright and author information
- Improved package-level metadata access
- Version number prominently displayed in README

## [0.7.0] - 2025-09-06

### Added
- Google Cloud authentication support (Application Default Credentials)
- New `--auth-mode` CLI flag for authentication method selection
- Enhanced GUI Settings with auth mode selector and helper buttons
- Comprehensive API enablement documentation

### Changed
- Improved Windows/PowerShell compatibility
- Project renamed to ImageAI

## [0.6.0] - 2025-08-29

### Added
- OpenAI provider with DALL·E-3 and DALL·E-2 support
- Per-provider API key management
- Provider switching in GUI and CLI

### Improved
- Enhanced error messages and guidance

## [0.5.0] - 2025-08-29

### Changed
- Add Gemini image generation templates and defaults

## [0.4.0] - 2025-08-29

### Added
- Initial version tracking
- Core functionality implementation

## [0.3.0] - 2025-08-29

### Added
- Initial public release
- Google Gemini integration
- GUI and CLI interfaces
- Auto-save with metadata sidecars
- Template system

## [0.2.0] - 2025-08-29

### Changed
- Update screenshot and add version to main.py
- Improve image saving and UI layout in app and CLI
- Initial commit

## Notes

### Versioning
- Major version (X.0.0): Breaking changes or major feature additions
- Minor version (0.X.0): New features, backwards compatible
- Patch version (0.0.X): Bug fixes and minor improvements

### Future Releases
See [Plans/](Plans/) directory for upcoming features and roadmap.