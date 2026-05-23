// ── Markdown (minimal subset) ─────────────────────────────────────────────
function renderMarkdown(text) {
  return text
    .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
    .replace(/\*(.+?)\*/g, "<em>$1</em>")
    .replace(/`(.+?)`/g, "<code>$1</code>")
    .replace(/^[-•] (.+)/gm, "<li>$1</li>")
    .replace(/(<li>.*<\/li>)/s, "<ul>$1</ul>")
    .replace(/\n/g, "<br>");
}

// ── Add a message bubble ──────────────────────────────────────────────────
function addMessage(text, role) {
  const messages = document.getElementById("messages");

  const wrap = document.createElement("div");
  wrap.className = `bubble-wrap ${role}`;

  if (role === "bot") {
    const avatar = document.createElement("div");
    avatar.className = "bubble-avatar";
    avatar.textContent = "🌿";
    wrap.appendChild(avatar);
  }

  const bubble = document.createElement("div");
  bubble.className = `bubble ${role}`;
  bubble.innerHTML = renderMarkdown(text);
  wrap.appendChild(bubble);

  messages.appendChild(wrap);
  messages.scrollTop = messages.scrollHeight;
  return bubble;
}

// ── Crisis banner ─────────────────────────────────────────────────────────
function showCrisisBanner(resources) {
  const banner = document.getElementById("crisis-banner");
  const list = document.getElementById("crisis-lines");
  list.innerHTML = "";
  resources.forEach(r => {
    const li = document.createElement("li");
    li.textContent = `${r.name}: ${r.contact}`;
    list.appendChild(li);
  });
  banner.classList.remove("hidden");
  // Shift chat area down
  document.querySelector(".app").style.marginTop = banner.offsetHeight + "px";
}

function closeCrisisBanner() {
  document.getElementById("crisis-banner").classList.add("hidden");
  document.querySelector(".app").style.marginTop = "0";
}

// ── Mood indicator ────────────────────────────────────────────────────────
const MOOD_DISPLAY = {
  sad:     { label: "Feeling sad", color: "#4a9d8f" },
  anxious: { label: "Feeling anxious", color: "#ed8936" },
  angry:   { label: "Feeling angry", color: "#c53030" },
  stressed:{ label: "Feeling stressed", color: "#805ad5" },
  lonely:  { label: "Feeling lonely", color: "#3182ce" },
  tired:   { label: "Feeling tired", color: "#718096" },
  happy:   { label: "Feeling happy", color: "#38a169" },
  hopeful: { label: "Feeling hopeful", color: "#48bb78" },
};

function updateMoodIndicator(mood) {
  const el = document.getElementById("mood-indicator");
  const label = document.getElementById("mood-label");
  if (mood && MOOD_DISPLAY[mood]) {
    const m = MOOD_DISPLAY[mood];
    label.textContent = m.label;
    el.style.background = m.color + "22";
    el.style.color = m.color;
    el.classList.remove("hidden");
  }
}

// ── Typing indicator ──────────────────────────────────────────────────────
function showTyping() { document.getElementById("typing").classList.remove("hidden"); }
function hideTyping() { document.getElementById("typing").classList.add("hidden"); }

// ── Auto-grow textarea ────────────────────────────────────────────────────
const textarea = document.getElementById("user-input");
textarea.addEventListener("input", () => {
  textarea.style.height = "auto";
  textarea.style.height = textarea.scrollHeight + "px";
});
textarea.addEventListener("keydown", (e) => {
  if (e.key === "Enter" && !e.shiftKey) {
    e.preventDefault();
    sendMessage();
  }
});

// ── Send a message ────────────────────────────────────────────────────────
async function sendMessage() {
  const input = document.getElementById("user-input");
  const text = input.value.trim();
  if (!text) return;

  input.value = "";
  input.style.height = "auto";
  document.getElementById("send-btn").disabled = true;

  addMessage(text, "user");
  showTyping();

  try {
    const res = await fetch("/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: text }),
    });
    const data = await res.json();

    // Simulate a short thinking delay so it feels natural
    await new Promise(r => setTimeout(r, 600 + Math.random() * 400));
    hideTyping();

    addMessage(data.text, "bot");

    if (data.is_crisis) showCrisisBanner(data.resources);
    if (data.mood) updateMoodIndicator(data.mood);

  } catch {
    hideTyping();
    addMessage("Sorry, something went wrong. Please try again.", "bot");
  } finally {
    document.getElementById("send-btn").disabled = false;
    input.focus();
  }
}

// ── Quick-action buttons ──────────────────────────────────────────────────
function sendQuick(command) {
  document.getElementById("user-input").value = command;
  sendMessage();
}

// ── Welcome message on load ───────────────────────────────────────────────
window.addEventListener("DOMContentLoaded", () => {
  setTimeout(() => {
    addMessage(
      "Hi, I'm MindfulChat — a safe space to talk about how you're feeling. 💙\n\n" +
      "I'm not a therapist, but I'm here to listen, offer coping tools, and connect you to real support if you need it.\n\n" +
      "**How are you feeling today?**",
      "bot"
    );
  }, 300);
});
