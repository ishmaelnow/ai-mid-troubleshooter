const API_BASE = import.meta.env.VITE_API_BASE || "http://localhost:8000";

async function postJSON(path, body) {
  const r = await fetch(`${API_BASE}${path}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!r.ok) throw new Error(`HTTP ${r.status}`);
  return r.json();
}

export const diagnose = (text) => postJSON("/diagnose", { text });
export const decide   = (text) => postJSON("/decide",   { text });
