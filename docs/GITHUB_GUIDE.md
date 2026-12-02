# GitHub Publishing and Contributor Guide

This guide describes the repository as it exists today and the checks to complete before publishing it publicly.

## Repository contents

```text
backend/       FastAPI service, configuration example, and pinned Python dependencies
  app/         API routes, request/response schemas, prompt builder, LLM adapter
extension/     Chrome Manifest V3 manifest, content script, and injected UI styles
docs/          Product specification, project state, and this guide
README.md      Public project overview and quick-start instructions
```

## Current implementation

- Chrome content script observes text selection and displays an **Explain** button.
- The injected sidebar presents the selected passage and an explanation.
- Requests include the selection, up to 800 characters of nearby text on each side, page title, URL, browser language, and a prompt identifier.
- FastAPI exposes `GET /health` and `POST /explain`.
- The backend defaults to a deterministic mock response. `openai_compatible` calls an OpenAI-style `/chat/completions` endpoint, such as LM Studio.
- A configurable mock fallback is enabled by default when model requests fail.

This describes code observed in the repository. It does not claim that browser or live-model testing has passed.

## Development setup

Use the root README for the full Chrome and LM Studio setup. The shortest backend setup is:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Copy `backend/.env.example` to `backend/.env` for local configuration. `.env` files are ignored by Git. Never commit real API keys, credentials, private URLs, or user data.

## API contract

### `GET /health`

Returns a basic status and the configured provider/model names.

### `POST /explain`

Example request:

```json
{
  "selected_text": "A short passage",
  "context_before": "Text immediately before the selection",
  "context_after": "Text immediately after the selection",
  "page_title": "Example page",
  "url": "https://example.org/article",
  "language": "en-US",
  "prompt_id": "default"
}
```

Example response:

```json
{
  "explanation": "A plain-language explanation.",
  "example": "A concrete example.",
  "analogy": "An optional analogy.",
  "summary": "A short summary."
}
```

The current prompt builder includes page title and URL in the prompt. `prompt_id` is accepted but does not yet select among prompt presets.

## Public release checklist

Before publishing the repository:

- Review every file and Git-tracked artifact for credentials, personal information, and private machine/network details.
- Confirm `.env`, virtual environments, caches, and local model files are excluded.
- Decide and add an open-source license if reuse is intended. A public GitHub repository without a license does not grant general reuse rights.
- Run a clean setup on a supported machine and verify the extension and a real model response.
- Add automated checks and document the supported Python and Chrome versions.
- Review extension permissions and backend CORS/network exposure before recommending broader use.

The current workspace does not contain Git metadata, so this review cannot inspect tracked files, branches, remotes, or commit history, and it cannot publish the repository. Initialize/clone the intended repository and review its status before the first public push.

## Known limitations and follow-up

- No automated tests or CI workflow are present in this workspace.
- Browser behavior has not been verified across sites; injected styles and document layout changes can conflict with site CSS.
- Selection context lookup is approximate and can be inaccurate for repeated text or complex DOM structures.
- The UI displays plain text, not Markdown.
- Error fallback returns mock content and may make a failed model call less obvious.
- CORS currently allows all origins. The API should remain bound to localhost for local use; review CORS and deployment security before exposing it beyond the host.
- No license, contribution policy, or release workflow has been selected.

## Contribution notes

Keep changes small and update `docs/PROJECT_SPEC.md` when product requirements or architecture change. Update `docs/PROJECT_STATE.md` when implementation status or durable decisions change. Do not mark an item complete until it has been implemented and, where applicable, verified.
