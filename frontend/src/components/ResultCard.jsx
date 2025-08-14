function Badge({ children, tone = "low" }) {
  const cls = tone === "high" ? "badge high" : tone === "medium" ? "badge med" : "badge low";
  return <span className={cls}>{children}</span>;
}

export default function ResultCard({ item }) {
  const { mode, input, data } = item;
  const sentiment = data.sentiment || data?.sentiment?.label || "";
  const conf = data.sentiment_confidence ?? data?.sentiment?.score ?? 0;
  const priority = (data.priority || "LOW").toUpperCase();
  const tone = priority === "HIGH" ? "high" : priority === "MEDIUM" ? "medium" : "low";

  return (
    <div className="card">
      <div className="muted">You:</div>
      <div className="input">{input}</div>
      <div className="meta">
        <Badge tone={tone}>{priority}</Badge>
        <span className="badge">Sentiment: {sentiment} ({conf.toFixed(2)})</span>
        <span className="badge">Mode: {mode}</span>
      </div>

      {mode === "decide" && data.type === "ask" ? (
        <div><strong>Follow-up:</strong> {data.question}</div>
      ) : (
        <>
          <div><strong>Issue:</strong> {data.issue ?? <span className="muted">None</span>}</div>
          <div className="solution"><strong>Solution:</strong> {data.solution}</div>
        </>
      )}
    </div>
  );
}
