import { useTroubleshooter } from "./hooks/useTroubleshooter";
import InputPanel from "./components/InputPanel";
import ResultCard from "./components/ResultCard";
import "./styles.css";

export default function App() {
  const { text, setText, mode, setMode, items, loading, error, send } = useTroubleshooter();

  return (
    <div className="wrap">
      <header><div className="dot" /><h1>AI Troubleshooter — React UI</h1></header>
      <InputPanel
        text={text} setText={setText}
        mode={mode} setMode={setMode}
        loading={loading} error={error}
        onSend={send}
      />
      <div className="log">
        {items.length === 0
          ? <div className="muted">No messages yet. Describe a problem and click <b>Send</b>.</div>
          : items.map((it) => <ResultCard key={it.id} item={it} />)}
      </div>
      <footer>Backend: <code>{import.meta.env.VITE_API_BASE || "http://localhost:8000"}</code></footer>
    </div>
  );
}
