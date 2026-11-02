
const $ = (id) => document.getElementById(id);

let digests = [];
let activeDigest = null;
let showAll = false;

// Prevent unsafe HTML insertion
const escapeHtml = (value) =>
  String(value ?? "").replace(/[&<>"']/g, (char) => ({
    "&": "&amp;",
    "<": "&lt;",
    ">": "&gt;",
    '"': "&quot;",
    "'": "&#39;"
  })[char]);

// Allow only safe external URLs
function safeUrl(url) {
  try {
    const parsed = new URL(url);
    return ["http:", "https:"].includes(parsed.protocol)
      ? parsed.href
      : "#";
  } catch {
    return "#";
  }
}

// Render inline Markdown
function inlineMd(text) {
  let result = escapeHtml(text);

  result = result.replace(
    /\[([^\]]+)\]\((https?:\/\/[^\s)]+)\)/g,
    (_, title, url) =>
      `<a href="${escapeHtml(safeUrl(url))}" target="_blank" rel="noopener noreferrer">${title} ↗</a>`
  );

  result = result
    .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
    .replace(/`([^`]+)`/g, "<code>$1</code>")
    .replace(/\*([^*]+)\*/g, "<em>$1</em>");

  return result;
}

// Convert Markdown into HTML
function renderMarkdown(markdown) {
  const result = [];
  let inList = false;

  function endList() {
    if (inList) {
      result.push("</ul>");
      inList = false;
    }
  }

  for (const raw of String(markdown ?? "").split("\n")) {
    const line = raw.trim();

    if (!line) {
      endList();
      continue;
    }

    if (/^#{1,6} /.test(line)) {
      endList();

      const level = Math.min(
        line.match(/^#+/)[0].length,
        4
      );

      result.push(
        `<h${level}>${inlineMd(line.slice(level).trim())}</h${level}>`
      );
    } else if (/^[-*] /.test(line)) {
      if (!inList) {
        result.push("<ul>");
        inList = true;
      }

      result.push(`<li>${inlineMd(line.slice(2))}</li>`);
    } else if (/^\d+\. /.test(line)) {
      if (!inList) {
        result.push("<ul>");
        inList = true;
      }

      result.push(
        `<li>${inlineMd(line.replace(/^\d+\. /, ""))}</li>`
      );
    } else {
      endList();
      result.push(`<p>${inlineMd(line)}</p>`);
    }
  }

  endList();

  return result.join("");
}

// Display notifications
function showMessage(message, isError = false) {
  const element = $("message");

  element.textContent = message;
  element.classList.toggle("error", isError);
  element.hidden = false;

  element.scrollIntoView({
    behavior: "smooth",
    block: "nearest"
  });
}

// Generate digest card preview
function preview(digest) {
  return (
    String(digest.content ?? "")
      .split("\n")
      .filter((line) => line && !line.startsWith("#"))
      .join(" ")
      .replace(/\[([^\]]+)\]\([^)]+\)/g, "$1")
      .replace(/[*`]/g, "")
      .slice(0, 155) ||
    "Explore the latest findings in this research digest."
  );
}

// Render research digest cards
function render() {
  const query = $("filter-input").value.toLowerCase().trim();

  const filtered = digests.filter((digest) =>
    String(digest.topic ?? "").toLowerCase().includes(query)
  );

  const list = showAll || query
    ? filtered
    : filtered.slice(0, 6);

  $("stat-total").textContent = digests.length;

  $("stat-topics").textContent = new Set(
    digests.map((digest) =>
      String(digest.topic ?? "").toLowerCase()
    )
  ).size;

  $("stat-sources").textContent = digests.reduce(
    (total, digest) => total + Number(digest.sources || 0),
    0
  );

  $("digest-list").innerHTML = list.length
    ? list.map((digest) => `
      <article class="digest-card">
        <div class="card-top">
          <span class="tag">
            ${escapeHtml(
              digest.topic.length > 20
                ? digest.topic.slice(0, 20) + "…"
                : digest.topic
            )}
          </span>

          <span class="date">
            ${escapeHtml(digest.date)}
          </span>
        </div>

        <h3>${escapeHtml(digest.topic)}</h3>

        <p>${escapeHtml(preview(digest))}</p>

        <div class="card-foot">
          <span class="sources">
            ↗ ${Number(digest.sources || 0)} sources linked
          </span>

          <button data-id="${escapeHtml(digest.id)}">
            Read digest →
          </button>
        </div>
      </article>
    `).join("")
    : `<div class="empty">
         No digests found. Generate your first digest.
       </div>`;

  $("view-all").textContent = showAll
    ? "Show recent ↑"
    : "View all ↗";
}

// Fetch saved digests from FastAPI
async function loadDigests() {
  try {
    const response = await fetch("/api/digests");

    if (!response.ok) {
      throw new Error("Unable to load digests");
    }

    const data = await response.json();

    if (!Array.isArray(data)) {
      throw new Error("Invalid digest response");
    }

    digests = data;
    render();
  } catch (error) {
    $("digest-list").innerHTML = `
      <div class="empty">
        ${escapeHtml(error.message)}
        Check that the Python server is running.
      </div>
    `;
  }
}

// Open selected digest
function openDigest(id) {
  activeDigest = digests.find(
    (digest) => String(digest.id) === String(id)
  );

  if (!activeDigest) return;

  $("modal-title").textContent = activeDigest.topic;

  $("modal-subtitle").textContent =
    `${activeDigest.date} · ${activeDigest.sources} sources linked`;

  $("modal-content").innerHTML =
    renderMarkdown(activeDigest.content);

  $("modal").hidden = false;
  document.body.style.overflow = "hidden";

  $("close-modal").focus();
}

// Close digest modal
function closeDigest() {
  $("modal").hidden = true;
  document.body.style.overflow = "";
  activeDigest = null;
}

// Digest card interactions
$("digest-list").addEventListener("click", (event) => {
  const button = event.target.closest("button[data-id]");

  if (button) {
    openDigest(button.dataset.id);
  }
});

$("close-modal").onclick = closeDigest;
$("modal-backdrop").onclick = closeDigest;

document.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && !$("modal").hidden) {
    closeDigest();
  }
});

// Search and navigation
$("filter-input").addEventListener("input", render);

$("view-all").onclick = () => {
  showAll = !showAll;
  render();
};

function setPage(library) {
  showAll = library;

  $("page-label").textContent =
    library ? "Digest library" : "Overview";

  $("list-heading").textContent =
    library ? "Your digest library" : "Recent digests";

  $("nav-overview").classList.toggle("active", !library);
  $("nav-library").classList.toggle("active", library);

  render();

  if (library) {
    $("list-heading").scrollIntoView({
      behavior: "smooth",
      block: "start"
    });
  }
}

$("nav-overview").onclick = () => setPage(false);
$("nav-library").onclick = () => setPage(true);

// Topic suggestion buttons
document.querySelectorAll("[data-topic]").forEach((button) => {
  button.onclick = () => {
    $("topic-input").value = button.dataset.topic;
    $("topic-input").focus();

    window.scrollTo({
      top: 0,
      behavior: "smooth"
    });
  };
});

// Generate new research digest
$("generate-form").addEventListener("submit", async (event) => {
  event.preventDefault();

  const topic = $("topic-input").value.trim();

  if (topic.length < 2) {
    showMessage(
      "Enter a topic with at least 2 characters.",
      true
    );
    return;
  }

  const button = $("generate-btn");

  button.disabled = true;
  button.textContent = "◷ Researching…";

  $("message").hidden = true;

  try {
    const response = await fetch("/api/generate", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        topic: topic,
        publish: $("publish-toggle").checked
      })
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(
        typeof data.detail === "string"
          ? data.detail
          : "Digest generation failed."
      );
    }

    if (data.status === "no_new_items") {
      showMessage(data.message || "No new research found.");
      return;
    }

    await loadDigests();

    const warning = data.warning
      ? ` ${data.warning}`
      : "";

    showMessage(
      `Digest ready: ${topic} · ${data.new_items ?? 0} new items reviewed.${warning}`
    );

    if (data.digest?.id) {
      openDigest(data.digest.id);
    }

  } catch (error) {
    showMessage(error.message, true);

  } finally {
    button.disabled = false;
    button.innerHTML = "✦ <span>Generate digest</span>";
  }
});

// Copy digest as Markdown
$("copy-digest").onclick = async () => {
  if (!activeDigest) return;

  try {
    await navigator.clipboard.writeText(
      activeDigest.content
    );

    $("copy-digest").textContent = "✓ Copied";

    setTimeout(() => {
      $("copy-digest").textContent = "⧉ Copy markdown";
    }, 1800);

  } catch {
    alert("Copy unavailable in this browser.");
  }
};

// Download digest as Markdown file
$("download-digest").onclick = () => {
  if (!activeDigest) return;

  const blob = new Blob(
    [activeDigest.content],
    { type: "text/markdown;charset=utf-8" }
  );

  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");

  link.href = url;
  link.download = `${activeDigest.id}.md`;

  document.body.appendChild(link);
  link.click();
  link.remove();

  setTimeout(() => URL.revokeObjectURL(url), 1000);
};

// Show current date
$("today").textContent = new Date().toLocaleDateString(
  "en-US",
  {
    day: "numeric",
    month: "short",
    year: "numeric"
  }
);

// Check backend status
async function checkEngineStatus() {
  try {
    const response = await fetch("/api/health");

    if (!response.ok) {
      throw new Error("Backend offline");
    }

    $("engine-status").textContent = "Online";

  } catch {
    $("engine-status").textContent = "Offline";
  }
}

// Initialize dashboard
checkEngineStatus();
loadDigests();
