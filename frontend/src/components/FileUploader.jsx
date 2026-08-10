import { FileText, Upload } from "lucide-react";

export default function FileUploader({ file, isLoading, onFileChange, onSubmit }) {
  return (
    <form className="upload-panel" onSubmit={onSubmit}>
      <label className="file-drop">
        <FileText aria-hidden="true" size={34} />
        <span>{file ? file.name : "Choose a document"}</span>
        <small>TXT, PDF, or DOCX</small>
        <input
          accept=".txt,.pdf,.docx"
          disabled={isLoading}
          onChange={(event) => onFileChange(event.target.files?.[0] || null)}
          type="file"
        />
      </label>

      <button disabled={!file || isLoading} type="submit">
        <Upload aria-hidden="true" size={18} />
        {isLoading ? "Summarizing..." : "Summarize"}
      </button>
    </form>
  );
}
