import { useState } from "react";

import FileUploader from "../components/FileUploader";
import SummaryResult from "../components/SummaryResult";


const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000/api";


export default function Home() {
  const [file, setFile] = useState(null);
  const [summary, setSummary] = useState("");
  const [error, setError] = useState("");
  const [isLoading, setIsLoading] = useState(false);

  async function handleSubmit(event) {
    event.preventDefault();
    if (!file) return;

    setIsLoading(true);
    setError("");
    setSummary("");

    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await fetch(`${API_URL}/summarize`, {
        method: "POST",
        body: formData,
      });
      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Unable to summarize the document.");
      }

      setSummary(data.summary);
    } catch (requestError) {
      setError(requestError.message);
    } finally {
      setIsLoading(false);
    }
  }

  return (
    <main className="app-shell">
      <section className="workspace">
        <div className="intro">
          <h1>Document Summarizer</h1>
          <p>Upload a document and get a clean, focused summary.</p>
        </div>

        <FileUploader
          file={file}
          isLoading={isLoading}
          onFileChange={setFile}
          onSubmit={handleSubmit}
        />

        <SummaryResult error={error} summary={summary} />
      </section>
    </main>
  );
}
