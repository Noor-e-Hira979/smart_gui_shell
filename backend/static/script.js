const terminal = document.getElementById("terminal");
const input = document.getElementById("command");
const suggestions = document.getElementById("suggestions");
const safeBtn = document.getElementById("safeBtn");

let history = [];
let index = -1;
let chart = null;

function append(text) {
  const line = document.createElement("div");
  line.textContent = text;
  terminal.appendChild(line);
  terminal.scrollTop = terminal.scrollHeight;
}

/* COMMAND INPUT */
input.addEventListener("keydown", async e => {
  if (e.key === "Enter") {
    const cmd = input.value.trim();
    if (!cmd) return;

    history.push(cmd);
    index = history.length;

    append("> " + cmd);
    input.value = "";
    suggestions.innerHTML = "";

    const res = await fetch("/run", {
      method: "POST",
      headers: {"Content-Type":"application/json"},
      body: JSON.stringify({command: cmd})
    });

    const data = await res.json();
    append(data.output || "(no output)");
  }

  if (e.key === "ArrowUp" && index > 0) {
    index--;
    input.value = history[index];
  }

  if (e.key === "ArrowDown") {
    index++;
    input.value = history[index] || "";
  }
});

/* AUTO SUGGEST */
input.addEventListener("input", async () => {
  const q = input.value;
  if (!q) {
    suggestions.innerHTML = "";
    return;
  }

  const res = await fetch(`/suggest?q=${q}`);
  const data = await res.json();

  suggestions.innerHTML = "";
  data.forEach(cmd => {
    const li = document.createElement("li");
    li.textContent = cmd;
    li.onclick = () => {
      input.value = cmd;
      suggestions.innerHTML = "";
    };
    suggestions.appendChild(li);
  });
});

/* BUTTONS */
function clearTerminal() {
  terminal.innerHTML = "";
}

/* SAFE MODE */
async function toggleSafeMode() {
  const res = await fetch("/safe");
  const data = await res.json();

  if (data.enabled) {
    safeBtn.className = "safe-on";
    safeBtn.textContent = "Safe Mode ON";
  } else {
    safeBtn.className = "safe-off";
    safeBtn.textContent = "Safe Mode OFF";
  }

  append("🛡 Safe Mode: " + (data.enabled ? "ENABLED" : "DISABLED"));
}

/* ANALYTICS */
async function openAnalytics() {
  const res = await fetch("/analytics");
  const data = await res.json();

  document.getElementById("analyticsModal").style.display = "flex";

  const ctx = document.getElementById("chart").getContext("2d");

  if (chart) chart.destroy();

  chart = new Chart(ctx, {
    type: "bar",
    data: {
      labels: Object.keys(data),
      datasets: [{
        data: Object.values(data),
        backgroundColor: "#38bdf8"
      }]
    },
    options: {
      plugins: { legend: { display: false } }
    }
  });
}

function closeAnalytics() {
  document.getElementById("analyticsModal").style.display = "none";
}
