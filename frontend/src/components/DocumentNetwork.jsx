
import { useState } from "react";
import "../styles/network.css";

// Demo documents — not actual database records.
const documents = [
  {
    id: 1,
    title: "Employee Records",
    department: "HR",
    x: 20,
    y: 23,
  },
  {
    id: 2,
    title: "Onboarding Guide",
    department: "HR",
    x: 20,
    y: 76,
  },
  {
    id: 3,
    title: "Financial Reports",
    department: "Finance",
    x: 80,
    y: 23,
  },
  {
    id: 4,
    title: "Budget Analysis",
    department: "Finance",
    x: 80,
    y: 76,
  },
];

export default function DocumentNetwork() {
  const [department, setDepartment] = useState("HR");
  const [selectedDocument, setSelectedDocument] = useState(null);

  const accessibleCount = documents.filter(
    (document) => document.department === department
  ).length;

  function switchDepartment(nextDepartment) {
    setDepartment(nextDepartment);
    setSelectedDocument(null);
  }

  return (
    <div className="network-demo">
      <div className="network-topbar">
        <span className="network-eyebrow">
          <span className="network-status-dot" />
          SECURE NETWORK ONLINE
        </span>

        <span className="network-version">
          LOCKYN / VISUAL DEMO
        </span>
      </div>

      <div className="network-toolbar">
        <div>
          <span className="network-toolbar-label">
            ACCESS PREVIEW
          </span>
          <p className="network-toolbar-caption">
            Switch departments to explore document visibility.
          </p>
        </div>

        <div className="network-switch" role="group" aria-label="Department preview">
          {["HR", "Finance"].map((item) => (
            <button
              key={item}
              type="button"
              className={department === item ? "active" : ""}
              aria-pressed={department === item}
              onClick={() => switchDepartment(item)}
            >
              {item}
            </button>
          ))}
        </div>
      </div>

      <div className="network-scene">
        <div className="network-grid" />

        <div className="network-aura" />

        {/* SVG connections behind document nodes */}
        <svg
          className="network-connections"
          viewBox="0 0 100 100"
          preserveAspectRatio="none"
          aria-hidden="true"
        >
          {documents.map((document) => {
            const allowed = document.department === department;

            return (
              <line
                key={document.id}
                className={`network-line ${allowed ? "allowed" : "restricted"}`}
                x1="50"
                y1="50"
                x2={document.x}
                y2={document.y}
              />
            );
          })}
        </svg>

        {/* Central AI intelligence core */}
        <div className="network-core">
          <div className="network-core-orbit orbit-one" />
          <div className="network-core-orbit orbit-two" />

          <div className="network-core-inner">
            <svg viewBox="0 0 48 48" aria-hidden="true">
              <path
                d="M13 10V36H36"
                stroke="currentColor"
                strokeWidth="4"
                strokeLinecap="round"
                strokeLinejoin="round"
                fill="none"
              />
              <circle cx="13" cy="10" r="3" fill="currentColor" />
              <circle cx="36" cy="36" r="3" fill="currentColor" />
              <path
                d="M16 13L34 20V33"
                stroke="currentColor"
                strokeWidth="1.5"
                strokeDasharray="3 4"
                fill="none"
              />
            </svg>
          </div>

          <span className="network-core-label">
            LOCKYN AI
          </span>
        </div>

        {/* Floating document cards */}
        {documents.map((document) => {
          const allowed = document.department === department;

          return (
            <button
              key={document.id}
              type="button"
              className={`network-document ${
                allowed ? "is-allowed" : "is-restricted"
              }`}
              style={{
                left: `${document.x}%`,
                top: `${document.y}%`,
              }}
              onClick={() => setSelectedDocument(document)}
            >
              <span className="network-document-icon" aria-hidden="true">
                <svg viewBox="0 0 24 24" fill="none">
                  <path
                    d="M6 3H14L19 8V21H6V3Z"
                    stroke="currentColor"
                    strokeWidth="1.5"
                  />
                  <path
                    d="M14 3V8H19M9 12H16M9 16H15"
                    stroke="currentColor"
                    strokeWidth="1.3"
                  />
                </svg>
              </span>

              <span className="network-document-text">
                <strong>{document.title}</strong>
                <small>{document.department}</small>
              </span>

              <span
                className="network-access-icon"
                aria-label={allowed ? "Accessible" : "Restricted"}
              >
                {allowed ? "✓" : "×"}
              </span>
            </button>
          );
        })}
      </div>

      <div className="network-bottom">
        <div className="network-stat">
          <span className="network-stat-label">
            ACTIVE DEPARTMENT
          </span>
          <strong>{department}</strong>
        </div>

        <div className="network-stat">
          <span className="network-stat-label">
            ACCESSIBLE DOCUMENTS
          </span>
          <strong>
            {String(accessibleCount).padStart(2, "0")} /{" "}
            {String(documents.length).padStart(2, "0")}
          </strong>
        </div>

        <div className="network-stat">
          <span className="network-stat-label">
            SECURITY MODEL
          </span>
          <strong>ROLE-BASED</strong>
        </div>
      </div>

      <p className="network-feedback" aria-live="polite">
        {selectedDocument
          ? selectedDocument.department === department
            ? `${selectedDocument.title}: access permitted for ${department}.`
            : `${selectedDocument.title}: access restricted for ${department}.`
          : "Select a document node to inspect its simulated access status."}
      </p>
    </div>
  );
}
