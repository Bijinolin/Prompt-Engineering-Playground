const els = {
  task: document.getElementById("task"),
  generateBtn: document.getElementById("generateBtn"),
  clearBtn: document.getElementById("clearBtn"),
  errorBox: document.getElementById("errorBox"),
  advancedOutput: document.getElementById("advancedOutput"),
  copyAdvanced: document.getElementById("copyAdvanced"),
};

function showError(msg) {
  els.errorBox.textContent = msg;
  els.errorBox.classList.remove("hidden");
}

function clearError() {
  els.errorBox.textContent = "";
  els.errorBox.classList.add("hidden");
}

function setOutput(advancedPrompt) {
  const text = advancedPrompt || "";
  els.advancedOutput.textContent = text;
  els.copyAdvanced.disabled = !text.trim();
}

async function generate() {
  clearError();
  setOutput("");
  const basicPrompt = (els.task.value || "").trim();
  if (!basicPrompt) {
    showError("Enter a basic prompt first.");
    return;
  }
  els.generateBtn.disabled = true;
  els.generateBtn.textContent = "Generating…";
  try {
    const res = await fetch("/api/playground", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        basic_prompt: basicPrompt,
      }),
    });
    if (!res.ok) {
      const data = await res.json().catch(() => ({}));
      showError(typeof data.detail === "string" ? data.detail : "Failed to generate.");
      return;
    }
    const data = await res.json();
    setOutput(data.advanced_prompt || "");
  } catch (e) {
    showError(e?.message || "Failed to generate prompt.");
  } finally {
    els.generateBtn.disabled = false;
    els.generateBtn.textContent = "Generate prompts";
  }
}

async function copyText(text, buttonEl) {
  const t = (text || "").trim();
  if (!t) return;
  try {
    await navigator.clipboard.writeText(t);
    const orig = buttonEl.textContent;
    buttonEl.textContent = "Copied!";
    setTimeout(() => (buttonEl.textContent = orig), 1200);
  } catch {
    showError("Copy failed. Select the text and copy manually.");
  }
}

function clearAll() {
  clearError();
  els.task.value = "";
  setOutput("");
}

els.generateBtn.addEventListener("click", generate);
els.clearBtn.addEventListener("click", clearAll);
els.copyAdvanced.addEventListener("click", () =>
  copyText(els.advancedOutput.textContent, els.copyAdvanced)
);

setOutput("");
