# Project State

**Last reviewed:** 2026-12-02

## Current stage

AI Context Sidebar is an early local-first MVP prototype. The repository contains a no-build Chrome Manifest V3 content-script UI and a FastAPI backend skeleton with mock and OpenAI-compatible provider paths.

This is a source review only. The current workspace has no Git metadata, and no browser session, backend run, automated test run, or live LM Studio response was verified during this review. Treat runtime behavior as unconfirmed until a clean setup is exercised.

## Implemented in source

- Manifest V3 extension manifest, content script, and stylesheet.
- Selection detection and floating **Explain** button.
- Injected right sidebar, Escape/close behavior, desktop page shift, and narrow-screen overlay styling.
- Request containing selected text, approximate surrounding text, page title, URL, browser language, and prompt ID.
- FastAPI `GET /health` and `POST /explain` routes with Pydantic schemas.
- Prompt builder and structured explanation response shape.
- Mock provider as the default configuration.
- OpenAI-compatible `/chat/completions` adapter and configurable mock fallback.
- `.env.example` with placeholder local settings; `.env` is ignored.

## Not yet verified

- Chrome install and selection-to-sidebar flow on real websites.
- Backend installation and endpoint behavior in a clean environment.
- Live model response from LM Studio.
- Error, retry, and loading behavior under slow or malformed model responses.
- CORS, browser permissions, and layout interactions on a range of sites.

## Remaining MVP work

1. Run the backend and verify `/health` and `/explain` in mock mode.
2. Load the unpacked extension in Chrome and inspect the flow on representative sites.
3. Connect LM Studio and verify parsing of an actual model response.
4. Improve backend error reporting and make fallback status clearer in the UI.
5. Improve context extraction and add Markdown rendering only with safe sanitization.

## Public GitHub preparation

- Added a public-facing English README and contributor/publishing guide.
- The workspace is not a Git repository; no remotes, branches, tracked-file status, or commit history can be reviewed here.
- No license has been chosen. Decide whether and how to license the project before inviting reuse.
- Source review found no populated credential in the inspected files. The `.env.example` key is the placeholder `lm-studio`; still review the actual Git staging area before a public push.
- No automated tests or CI configuration are present.

See `docs/GITHUB_GUIDE.md` for the public release checklist and `docs/PROJECT_SPEC.md` for the product scope and roadmap.

## Durable architecture decisions

- Keep the first UI as an injected content-script sidebar to iterate quickly around selected text.
- Shift the page on wide screens and overlay the sidebar on narrow screens.
- Route model calls through a local FastAPI service so provider settings stay out of the extension.
- Target LM Studio through its OpenAI-compatible API first; keep mock mode for UI development.
- Keep user content local by default. If configured to a remote OpenAI-compatible endpoint, selected content and page metadata are sent there.

## Changelog

### 2026-12-02

- Re-reviewed the source tree against the prior specification and state notes.
- Clarified implemented versus unverified behavior and refreshed the MVP follow-up list.
- Replaced the setup README with an English, GitHub-oriented project overview.
- Added `docs/GITHUB_GUIDE.md` with API, contributor notes, privacy implications, and a public-release checklist.
- Recorded that this workspace lacks Git metadata, so repository history, staging, remotes, and publication could not be inspected.

### 2026-07-02 (previously recorded)

- Initial extension and FastAPI prototype, mock response path, OpenAI-compatible adapter, and LM Studio setup documentation were recorded.

## Working agreement

- Keep `README.md` as the public quick-start overview.
- Keep `docs/GITHUB_GUIDE.md` as public contributor and publishing guidance.
- Keep `docs/PROJECT_SPEC.md` for product requirements, architecture, API, and roadmap.
- Keep `docs/PROJECT_STATE.md` current with implementation status, verification evidence, and decisions.
