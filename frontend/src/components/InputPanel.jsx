export default function InputPanel({ text, setText, mode, setMode, loading, error, onSend }) {
  const onKeyDown = (e) => {
    if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); onSend(); }
  };
  return (
    <div className="panel">
      <div className="left">
        <label htmlFor="text">Describe your issue</label>
        <textarea
          id="text"
          placeholder="e.g., Apps take forever to open and it freezes a lot."
          value={text}
          onChange={(e) => setText(e.target.value)}
          onKeyDown={onKeyDown}
        />
      </div>
      <div className="right">
        <div className="row">
          <input id="m-decide" type="radio" name="mode" value="decide"
                 checked={mode === "decide"} onChange={() => setMode("decide")} />
          <label htmlFor="m-decide">Ask/Answer (decide)</label>
        </div>
        <div className="row">
          <input id="m-diagnose" type="radio" name="mode" value="diagnose"
                 checked={mode === "diagnose"} onChange={() => setMode("diagnose")} />
          <label htmlFor="m-diagnose">Direct diagnose</label>
        </div>
        <button onClick={onSend} disabled={loading}>
          {loading ? "Sending…" : "Send"}
        </button>
        {error && <div className="err">Error: {error}</div>}
      </div>
    </div>
  );
}
