<div align="center">

# ✦ AI Context Sidebar

**Understand any passage without leaving the page.**

A local-first Chrome extension prototype that turns selected webpage text into a clear, structured explanation in an on-page sidebar.

[Getting started](#-get-started) · [Architecture](#-how-it-works) · [Roadmap](#-project-status) · [Documentation](#-documentation)

</div>

---

## ✨ What it does

Select text on a webpage and click **Explain**. The extension opens a sidebar and sends the selection, nearby text, page title, and page URL to a local FastAPI backend. The backend can return a mock response or ask an OpenAI-compatible local model endpoint for an explanation.

- 🖱️ Floating action button for selected text
- 📖 Injected sidebar with a desktop page shift and a narrow-screen overlay
- 🧩 Nearby text context included in the request
- 🔒 Local-first design: the browser extension talks to your local backend
- 🔌 LM Studio integration through its OpenAI-compatible API
- 🧪 Mock mode for trying the request flow without a model

> **Project stage:** early MVP/prototype. The code and documentation have been reviewed, but a real browser run and a real LM Studio response have not been verified in this workspace.

## 🧭 How it works

```text
Web page selection → Chrome content script → Local FastAPI backend → Mock or OpenAI-compatible model
                                      ↘ Explanation sidebar ← Structured response
```

The extension is a no-build Manifest V3 prototype using plain JavaScript and CSS. The backend uses FastAPI, Pydantic, and httpx.

## 🚀 Get started

### 1. Run the backend

Requires Python 3.10 or later (recommended; exact minimum has not yet been validated).

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

The backend starts in mock mode by default. Check `http://127.0.0.1:8000/health` in a browser.

### 2. Load the extension in Chrome

1. Open `chrome://extensions` and enable **Developer mode**.
2. Select **Load unpacked**.
3. Choose this repository's `extension` folder.
4. Open a regular webpage, select some text, and click **Explain**.

The extension requests `POST http://127.0.0.1:8000/explain`. If the backend is unavailable, the sidebar displays a local mock/fallback message.

### 3. Connect LM Studio (optional)

Start LM Studio's local server with a model loaded. In PowerShell, from the `backend` directory:

```powershell
Copy-Item .env.example .env
```

Edit `backend/.env`:

```dotenv
LLM_PROVIDER=openai_compatible
LLM_BASE_URL=http://127.0.0.1:1234/v1
LLM_MODEL=qwen3-8b-instruct
LLM_API_KEY=lm-studio
LLM_TIMEOUT_SECONDS=60
LLM_MOCK_FALLBACK=true
```

Set `LLM_MODEL` to the model identifier exposed by your LM Studio server. Restart the backend after changing settings. For a model server on another computer, use its LAN address only on a trusted network; avoid exposing the model API directly to the public internet.

## 🔌 API

`POST /explain` accepts `selected_text`, `context_before`, `context_after`, `page_title`, `url`, `language`, and `prompt_id`. It returns `explanation`, `example`, `analogy`, and `summary` strings. See [the project specification](docs/PROJECT_SPEC.md) for the example payload.

## 🛡️ Privacy notes

The extension sends selected text and page context, plus the page title and URL, to the configured backend. With the default settings, the backend is local. When an OpenAI-compatible endpoint is configured, this content is sent to that endpoint; its privacy depends on where and how that service runs. Review the endpoint before using sensitive content. The project currently has no accounts, analytics, history database, or cloud service.

## 🗺️ Project status

**Implemented in code:** selection detection, floating button, injected sidebar, context request payload, FastAPI `/health` and `/explain` endpoints, mock responses, and an OpenAI-compatible chat-completions adapter.

**Still to do:** verify the complete flow in Chrome, verify a real LM Studio response, improve error/loading/retry states, render Markdown, and refine context extraction. See the [roadmap](docs/PROJECT_SPEC.md#roadmap) and [current state](docs/PROJECT_STATE.md).

## 📚 Documentation

- [Project specification and roadmap](docs/PROJECT_SPEC.md)
- [Current project state and decisions](docs/PROJECT_STATE.md)
- [GitHub publishing and contributor guide](docs/GITHUB_GUIDE.md)

## ⚠️ Current limitations

- The extension injects UI into visited pages; site styles or restrictive pages may cause conflicts.
- Browser-internal pages and some protected pages do not allow content scripts.
- Context extraction is a simple text-container lookup and may not locate repeated selections precisely.
- The sidebar uses plain-text rendering; Markdown support is not implemented.
- Mock fallback can hide a backend/model failure behind a usable-looking response; inspect the technical detail in the sidebar.
- This repository does not yet include automated tests, a license, or a packaged Chrome Web Store release.

## 📄 License

No license has been selected yet. Until one is added, do not assume that the code is licensed for reuse or redistribution.

<div align="center">

*Built as a local-first reading assistant prototype.*

</div>
