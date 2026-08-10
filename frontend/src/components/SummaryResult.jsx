export default function SummaryResult({ error, summary }) {
  if (error) {
    return <section className="summary-panel error">{error}</section>;
  }

  if (!summary) {
    return (
      <section className="summary-panel empty">
        Upload a document to generate a summary.
      </section>
    );
  }

  return (
    <section className="summary-panel">
      <h2>Summary</h2>
      <p>{summary}</p>
    </section>
  );
}
