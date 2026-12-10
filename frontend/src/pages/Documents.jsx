
import { useRef, useState } from "react";
import DashboardSidebar from "../components/DashboardSidebar";
import "../styles/dashboard.css";
import "../styles/documents.css";

const MAX_FILE_SIZE = 10 * 1024 * 1024;

const initialDocuments = [
  {
    id: 1,
    name: "Employee Handbook.pdf",
    department: "HR",
    status: "Ready",
    type: "PDF",
  },
  {
    id: 2,
    name: "Onboarding Guide.txt",
    department: "HR",
    status: "Ready",
    type: "TXT",
  },
  {
    id: 3,
    name: "Finance Report.pdf",
    department: "Finance",
    status: "Restricted",
    type: "PDF",
  },
];

export default function Documents() {
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const [documents, setDocuments] = useState(initialDocuments);
  const [search, setSearch] = useState("");
  const [filter, setFilter] = useState("All");
  const [dragging, setDragging] = useState(false);
  const [message, setMessage] = useState("");

  const fileInputRef = useRef(null);

  const visibleDocuments = documents.filter((document) => {
    const matchesSearch = document.name
      .toLowerCase()
      .includes(search.toLowerCase());

    const matchesFilter =
      filter === "All" || document.status === filter;

    return matchesSearch && matchesFilter;
  });

  function handleFiles(files) {
    const selectedFiles = Array.from(files);

    if (selectedFiles.length === 0) return;

    const accepted = [];
    const rejected = [];

    selectedFiles.forEach((file) => {
      const extension = file.name.split(".").pop()?.toLowerCase();

      if (!["pdf", "txt"].includes(extension)) {
        rejected.push(`${file.name}: unsupported format`);
        return;
      }

      if (file.size > MAX_FILE_SIZE) {
        rejected.push(`${file.name}: exceeds 10 MB`);
        return;
      }

      accepted.push({
        id: crypto.randomUUID(),
        name: file.name,
        department: "HR",
        status: "Pending",
        type: extension.toUpperCase(),
      });
    });

    if (accepted.length > 0) {
      setDocuments((previous) => [...accepted, ...previous]);
    }

    setMessage(
      [
        accepted.length
          ? `${accepted.length} file(s) added to the demo list.`
          : "",
        ...rejected,
      ]
        .filter(Boolean)
        .join(" ")
    );

    // Files are NOT uploaded to FastAPI yet.
  }

  function handleDrop(event) {
    event.preventDefault();
    setDragging(false);
    handleFiles(event.dataTransfer.files);
  }

  return (
    <div className="dashboard-layout">
      <DashboardSidebar
        isOpen={sidebarOpen}
        onClose={() => setSidebarOpen(false)}
      />

      <main className="dashboard-main">
        <header className="dashboard-topbar">
          <div className="dashboard-topbar-left">
            <button
              className="dashboard-menu-button"
              type="button"
              aria-label="Open navigation"
              onClick={() => setSidebarOpen(true)}
            >
              ☰
            </button>
            <span>WORKSPACE / DOCUMENTS</span>
          </div>

          <span className="dashboard-demo-label">
            ● DEMO MODE
          </span>
        </header>

        <div className="dashboard-content">
          <div className="vault-heading">
            <div>
              <p className="dashboard-eyebrow">
                SECURE DOCUMENT MANAGEMENT
              </p>
              <h1>Document <span>Vault.</span></h1>
              <p>
                One place for your organization's knowledge.
              </p>
            </div>

            <button
              className="btn btn-primary"
              type="button"
              onClick={() => fileInputRef.current?.click()}
            >
              + Upload Document
            </button>
          </div>

          <input
            ref={fileInputRef}
            type="file"
            accept=".pdf,.txt"
            multiple
            hidden
            onChange={(event) => {
              handleFiles(event.target.files);
              event.target.value = "";
            }}
          />

          <div
            className={`vault-dropzone ${
              dragging ? "is-dragging" : ""
            }`}
            onDragEnter={(event) => {
              event.preventDefault();
              setDragging(true);
            }}
            onDragOver={(event) => event.preventDefault()}
            onDragLeave={(event) => {
              event.preventDefault();
              if (!event.currentTarget.contains(event.relatedTarget)) {
                setDragging(false);
              }
            }}
            onDrop={handleDrop}
          >
            <div className="vault-upload-icon">↥</div>
            <h2>Drop your documents here</h2>
            <p>PDF or TXT files, maximum 10 MB each.</p>

            <button
              className="btn btn-outline"
              type="button"
              onClick={() => fileInputRef.current?.click()}
            >
              Browse Files
            </button>

            <small>
              Frontend preview only — no server upload yet.
            </small>
          </div>

          {message && (
            <p className="vault-message" role="status">
              {message}
            </p>
          )}

          <section className="vault-library">
            <div className="vault-library-heading">
              <div>
                <p className="dashboard-eyebrow">
                  YOUR LIBRARY
                </p>
                <h2>Documents</h2>
              </div>

              <span>{visibleDocuments.length} shown</span>
            </div>

            <div className="vault-controls">
              <input
                type="search"
                placeholder="Search documents..."
                aria-label="Search documents"
                value={search}
                onChange={(event) => setSearch(event.target.value)}
              />

              <select
                value={filter}
                aria-label="Filter by status"
                onChange={(event) => setFilter(event.target.value)}
              >
                <option value="All">All statuses</option>
                <option value="Ready">Ready</option>
                <option value="Pending">Pending</option>
                <option value="Restricted">Restricted</option>
              </select>
            </div>

            <div className="vault-document-list">
              {visibleDocuments.map((document) => (
                <article
                  className="vault-document-row"
                  key={document.id}
                >
                  <div className="vault-file-icon">▤</div>

                  <div className="vault-file-details">
                    <strong>{document.name}</strong>
                    <small>
                      {document.type} · {document.department}
                    </small>
                  </div>

                  <span className="vault-status">
                    {document.status}
                  </span>
                </article>
              ))}

              {visibleDocuments.length === 0 && (
                <p className="vault-empty">
                  No documents match your search.
                </p>
              )}
            </div>
          </section>
        </div>
      </main>
    </div>
  );
}
