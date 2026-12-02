# Project Specification

## Vision

AI Context Sidebar is a Chrome extension that explains selected text directly in the browsing experience. The initial target is personal, local-first use. The architecture may later support hosted models, accounts, synchronization, and shared prompt packs.

## Product goals

- Explain unfamiliar words, phrases, sentences, and passages.
- Keep the user on the current page.
- Start with local AI through LM Studio; consider other providers later.
- Keep the explanation format and prompt system extensible.

## MVP user flow

1. The user selects text on a webpage.
2. A floating **Explain** button appears near the selection.
3. The user clicks **Explain**.
4. An injected right sidebar opens.
5. The extension sends the selection and page context to the configured local backend.
6. The backend builds a prompt and calls the mock provider or configured LLM.
7. The sidebar displays the structured response.

## MVP scope

- Selection detection and floating action button.
- Injected right sidebar; desktop page shift and narrow-screen overlay.
- Local FastAPI proxy and structured response schema.
- Context-aware request payload.
- Mock provider and configurable mock fallback.
- OpenAI-compatible provider path, initially intended for LM Studio.

The repository currently implements the main source paths, but browser and live-model behavior still need runtime verification. See `PROJECT_STATE.md` for current evidence and status.

## Preferred answer structure

1. Simple explanation
2. Example
3. Analogy, when useful
4. Short summary

The current UI renders plain text. Markdown rendering is future work and must use safe sanitization if implemented.

## Context payload

The extension sends:

- selected text
- text before and after the selection (currently approximate, limited to 800 characters each)
- page title and URL
- browser language
- prompt ID (accepted, but not yet used to choose a preset)

## Architecture

```text
Chrome Manifest V3
  -> Content script and injected sidebar
  -> Local FastAPI backend
  -> Prompt builder
  -> Mock provider or OpenAI-compatible adapter
  -> LM Studio or another compatible endpoint
```

The browser currently calls `http://127.0.0.1:8000/explain`. Keep the local service bound to localhost for local use. A remote model endpoint receives the selected content and page metadata forwarded by the backend.

## Current stack

- Chrome Manifest V3; plain JavaScript and CSS with no build step.
- FastAPI, Pydantic, and httpx.
- LM Studio-compatible chat completions adapter.
- Python dependencies are pinned in `backend/requirements.txt`.

## API

### `GET /health`

Returns a basic status and configured provider/model names.

### `POST /explain`

Request:

```json
{
  "selected_text": "string",
  "context_before": "string",
  "context_after": "string",
  "page_title": "string",
  "url": "string",
  "language": "auto",
  "prompt_id": "default"
}
```

Response:

```json
{
  "explanation": "string",
  "example": "string",
  "analogy": "string",
  "summary": "string"
}
```

## Roadmap

Checkboxes describe implementation status in source, not runtime verification. The main end-to-end paths have not yet been verified in a browser or against a live model.

### Phase 1: Browser MVP

- [x] Manifest V3 extension skeleton.
- [x] Detect selected text and show a floating **Explain** button.
- [x] Inject a right sidebar and display the selected text.
- [x] Send a request to the local backend.
- [x] Provide mock/fallback response rendering.
- [x] Apply desktop page shift and narrow-screen overlay styling.
- [ ] Verify flow in Chrome on representative websites and polish based on findings.

### Phase 2: Local backend

- [x] FastAPI skeleton, `/health`, and `/explain` schema.
- [x] Prompt builder and environment-based provider configuration.
- [x] OpenAI-compatible adapter intended for LM Studio.
- [x] Configurable mock fallback.
- [ ] Verify clean installation and mock endpoints.
- [ ] Verify a real LM Studio response and error cases.
- [ ] Improve error reporting and fallback visibility.
- [ ] Consider an Ollama adapter if needed.

### Phase 3: Context and rendering

- [ ] Improve context extraction around the exact selection.
- [ ] Add safe Markdown rendering.
- [ ] Add clearer loading, retry, and empty states.
- [ ] Validate language handling.

### Phase 4: Prompt system

- [ ] Add prompt presets.
- [ ] Add a prompt editor.
- [ ] Implement prompt variable injection and prompt ID selection.

### Phase 5: Dictionary and history

- [ ] Store explanation history with clear privacy controls.
- [ ] Add dictionary/search view and favorites.
- [ ] Support expanded explanations.

### Phase 6: Future hosted product

- [ ] Define whether hosted service is in scope.
- [ ] Add accounts, cloud synchronization, and hosted model providers only after privacy and security requirements are defined.
- [ ] Add prompt packs and dictionary import/export.
