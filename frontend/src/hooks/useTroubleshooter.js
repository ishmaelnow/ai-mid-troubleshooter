import { useState } from "react";
import { diagnose, decide } from "../services/api";

export function useTroubleshooter() {
  const [text, setText] = useState("");
  const [mode, setMode] = useState("decide");   // "decide" | "diagnose"
  const [items, setItems] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function send() {
    const q = text.trim();
    if (!q) return;
    setLoading(true);
    setError("");
    try {
      const data = mode === "decide" ? await decide(q) : await diagnose(q);
      setItems((prev) => [{ id: Date.now(), mode, input: q, data }, ...prev]);
      setText("");
    } catch (e) {
      setError(e.message || "Request failed");
    } finally {
      setLoading(false);
    }
  }

  return { text, setText, mode, setMode, items, loading, error, send };
}
