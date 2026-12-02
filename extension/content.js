(function () {
  const STATE = {
    selectedText: "",
    contextBefore: "",
    contextAfter: "",
    selectionRect: null,
    isLoading: false,
  };

  const IDS = {
    button: "ai-context-explain-button",
    sidebar: "ai-context-sidebar",
  };

  const CLASSES = {
    pageShifted: "ai-context-page-shifted",
    sidebarOpen: "ai-context-sidebar--open",
  };

  function getSelectionPayload() {
    const selection = window.getSelection();

    if (!selection || selection.rangeCount === 0) {
      return null;
    }

    const selectedText = selection.toString().trim();

    if (!selectedText) {
      return null;
    }

    const range = selection.getRangeAt(0);
    const rect = range.getBoundingClientRect();
    const container = getNearestTextContainer(range.commonAncestorContainer);
    const containerText = container ? container.innerText || container.textContent || "" : "";
    const selectedIndex = containerText.indexOf(selectedText);

    return {
      selectedText,
      rect,
      contextBefore:
        selectedIndex > 0 ? containerText.slice(Math.max(0, selectedIndex - 800), selectedIndex).trim() : "",
      contextAfter:
        selectedIndex >= 0
          ? containerText.slice(selectedIndex + selectedText.length, selectedIndex + selectedText.length + 800).trim()
          : "",
    };
  }

  function getNearestTextContainer(node) {
    const start = node.nodeType === Node.ELEMENT_NODE ? node : node.parentElement;

    if (!start) {
      return null;
    }

    return start.closest("article, main, section, p, li, blockquote, td, div") || document.body;
  }

  function showExplainButton(rect) {
    const button = getOrCreateButton();
    const top = window.scrollY + rect.bottom + 8;
    const left = window.scrollX + Math.min(rect.left, window.innerWidth - 120);

    button.style.top = `${Math.max(12, top)}px`;
    button.style.left = `${Math.max(12, left)}px`;
    button.hidden = false;
  }

  function hideExplainButton() {
    const button = document.getElementById(IDS.button);

    if (button) {
      button.hidden = true;
    }
  }

  function getOrCreateButton() {
    let button = document.getElementById(IDS.button);

    if (button) {
      return button;
    }

    button = document.createElement("button");
    button.id = IDS.button;
    button.type = "button";
    button.textContent = "Explain";
    button.hidden = true;
    button.addEventListener("mousedown", (event) => event.preventDefault());
    button.addEventListener("click", () => {
      if (!STATE.selectedText) {
        return;
      }

      openSidebar();
      requestExplanation();
      hideExplainButton();
    });

    document.documentElement.appendChild(button);

    return button;
  }

  function getOrCreateSidebar() {
    let sidebar = document.getElementById(IDS.sidebar);

    if (sidebar) {
      return sidebar;
    }

    sidebar = document.createElement("aside");
    sidebar.id = IDS.sidebar;
    sidebar.innerHTML = `
      <header class="ai-context-sidebar__header">
        <div>
          <p class="ai-context-sidebar__eyebrow">AI Context</p>
          <h2>Explanation</h2>
        </div>
        <button class="ai-context-sidebar__close" type="button" aria-label="Close sidebar">x</button>
      </header>
      <section class="ai-context-sidebar__selection">
        <p class="ai-context-sidebar__label">Selected text</p>
        <blockquote data-role="selection"></blockquote>
      </section>
      <section class="ai-context-sidebar__result" data-role="result"></section>
    `;

    sidebar.querySelector(".ai-context-sidebar__close").addEventListener("click", closeSidebar);

    document.documentElement.appendChild(sidebar);

    return sidebar;
  }

  function openSidebar() {
    const sidebar = getOrCreateSidebar();
    sidebar.querySelector('[data-role="selection"]').textContent = STATE.selectedText;
    sidebar.classList.add(CLASSES.sidebarOpen);
    document.documentElement.classList.add(CLASSES.pageShifted);
  }

  function closeSidebar() {
    const sidebar = document.getElementById(IDS.sidebar);

    if (sidebar) {
      sidebar.classList.remove(CLASSES.sidebarOpen);
    }

    document.documentElement.classList.remove(CLASSES.pageShifted);
  }

  async function requestExplanation() {
    const sidebar = getOrCreateSidebar();
    const result = sidebar.querySelector('[data-role="result"]');

    STATE.isLoading = true;
    result.innerHTML = `<div class="ai-context-sidebar__loading">Thinking...</div>`;

    try {
      const response = await fetch("http://127.0.0.1:8000/explain", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          selected_text: STATE.selectedText,
          context_before: STATE.contextBefore,
          context_after: STATE.contextAfter,
          page_title: document.title,
          url: window.location.href,
          language: navigator.language || "auto",
          prompt_id: "default",
        }),
      });

      if (!response.ok) {
        throw new Error(`Backend responded with ${response.status}`);
      }

      const data = await response.json();
      renderExplanation(result, data);
    } catch (error) {
      renderMockExplanation(result, error);
    } finally {
      STATE.isLoading = false;
    }
  }

  function renderExplanation(container, data) {
    container.innerHTML = `
      <article class="ai-context-sidebar__answer">
        <h3>Simple explanation</h3>
        <p></p>
        <h3>Example</h3>
        <p></p>
        <h3>Analogy</h3>
        <p></p>
        <h3>Summary</h3>
        <p></p>
      </article>
    `;

    const paragraphs = container.querySelectorAll("p");
    paragraphs[0].textContent = data.explanation || "No explanation returned.";
    paragraphs[1].textContent = data.example || "No example returned.";
    paragraphs[2].textContent = data.analogy || "No analogy returned.";
    paragraphs[3].textContent = data.summary || "No summary returned.";
  }

  function renderMockExplanation(container, error) {
    container.innerHTML = `
      <article class="ai-context-sidebar__answer">
        <div class="ai-context-sidebar__notice">
          Backend is not available yet, so this is a local mock response.
        </div>
        <h3>Simple explanation</h3>
        <p></p>
        <h3>Example</h3>
        <p></p>
        <h3>Summary</h3>
        <p></p>
        <details>
          <summary>Technical detail</summary>
          <p></p>
        </details>
      </article>
    `;

    const paragraphs = container.querySelectorAll("p");
    paragraphs[0].textContent = `This text appears to mean: "${STATE.selectedText}". The real AI response will appear here when the local backend is running.`;
    paragraphs[1].textContent = "Select text on any page, click Explain, and the extension will send the selection plus page context to the backend.";
    paragraphs[2].textContent = "MVP flow works: selection, floating button, sidebar, request payload, and fallback rendering.";
    paragraphs[3].textContent = error ? error.message : "Unknown backend error.";
  }

  document.addEventListener("mouseup", () => {
    window.setTimeout(() => {
      const payload = getSelectionPayload();

      if (!payload) {
        hideExplainButton();
        return;
      }

      STATE.selectedText = payload.selectedText;
      STATE.contextBefore = payload.contextBefore;
      STATE.contextAfter = payload.contextAfter;
      STATE.selectionRect = payload.rect;
      showExplainButton(payload.rect);
    }, 20);
  });

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") {
      hideExplainButton();
      closeSidebar();
    }
  });
})();
