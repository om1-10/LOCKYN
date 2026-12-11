
import { useState } from "react";
import DashboardSidebar from "../components/DashboardSidebar";
import "../styles/dashboard.css";
import { Link } from "react-router-dom";

// Illustrative UI data only — not from PostgreSQL.
const demoStats = [
  {
    label: "Documents",
    value: "04",
    icon: "▤",
    detail: "Sample records",
  },
  {
    label: "AI Queries",
    value: "12",
    icon: "◇",
    detail: "Example usage",
  },
  {
    label: "Department",
    value: "HR",
    icon: "▦",
    detail: "Preview role",
  },
  {
    label: "Workspace",
    value: "Demo",
    icon: "◈",
    detail: "API not connected",
  },
];

const demoDocuments = [
  {
    name: "Employee Handbook.pdf",
    type: "PDF Document",
    department: "HR",
    status: "Ready",
  },
  {
    name: "Onboarding Guide.txt",
    type: "Text Document",
    department: "HR",
    status: "Ready",
  },
  {
    name: "Budget Analysis.pdf",
    type: "PDF Document",
    department: "Finance",
    status: "Restricted",
  },
];

export default function Dashboard() {
  const [sidebarOpen, setSidebarOpen] = useState(false);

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
              aria-expanded={sidebarOpen}
              onClick={() => setSidebarOpen(true)}
            >
              ☰
            </button>

            <span>WORKSPACE / OVERVIEW</span>
          </div>

          <span className="dashboard-demo-label">
            ● DEMO MODE
          </span>
        </header>

        <div className="dashboard-content">
          <section className="dashboard-welcome">
            <div>
              <p className="dashboard-eyebrow">
                YOUR INTELLIGENCE WORKSPACE
              </p>

              <h1>
                Intelligence
                <span> Hub.</span>
              </h1>

              <p>
                One workspace for your documents,
                knowledge and secure AI.
              </p>
            </div>

            <div className="dashboard-welcome-mark">
              ◈
            </div>
          </section>

          <section className="dashboard-stats">
            {demoStats.map((stat) => (
              <article
                className="dashboard-stat-card"
                key={stat.label}
              >
                <div className="dashboard-stat-top">
                  <span>{stat.label}</span>
                  <span className="dashboard-stat-icon">
                    {stat.icon}
                  </span>
                </div>

                <strong>{stat.value}</strong>
                <small>{stat.detail}</small>
              </article>
            ))}
          </section>

          <section className="dashboard-panels">
            <div className="dashboard-panel">
              <div className="dashboard-panel-header">
                <div>
                  <p className="dashboard-eyebrow">
                    DOCUMENT INTELLIGENCE
                  </p>
                  <h2>Recent Documents</h2>
                </div>
                <Link
  to="/documents"
  className="dashboard-panel-action"
>
  View Vault <span aria-hidden="true">↗</span>
</Link>
              </div>

              <div className="dashboard-document-list">
                {demoDocuments.map((document) => (
                  <div
                    className="dashboard-document-row"
                    key={document.name}
                  >
                    <div className="dashboard-file-icon">
                      ▤
                    </div>

                    <div className="dashboard-file-info">
                      <strong>{document.name}</strong>
                      <small>
                        {document.type} ·{" "}
                        {document.department}
                      </small>
                    </div>

                    <span
                      className={`dashboard-file-status ${
                        document.status === "Restricted"
                          ? "restricted"
                          : ""
                      }`}
                    >
                      {document.status}
                    </span>
                  </div>
                ))}
              </div>
            </div>

            <div className="dashboard-panel dashboard-ai-panel">
              <p className="dashboard-eyebrow">
                LOCKYN INTELLIGENCE
              </p>

              <div className="dashboard-ai-symbol">
                ◈
              </div>

              <h2>
                Ask your
                <br />
                knowledge.
              </h2>

              <p>
                Search documents, discover relevant
                information and generate answers using
                authorized context.
              </p>

             <Link
  to="/chat"
  className="dashboard-ai-action"
>
  Open LOCKYN AI
  <span aria-hidden="true">↗</span>
</Link>
            </div>
          </section>

          <p className="dashboard-disclaimer">
            Preview only. Statistics, documents and
            permissions shown here are illustrative.
            Authentication and access control will be
            enforced by FastAPI after integration.
          </p>
        </div>
      </main>
    </div>
  );
}
