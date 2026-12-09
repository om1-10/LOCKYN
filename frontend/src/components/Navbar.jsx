
import { useState } from "react";
import "../styles/navbar.css";

function LockynLogo() {
  return (
    <div className="lockyn-brand">
      <div className="lockyn-logo" aria-hidden="true">
        <svg viewBox="0 0 40 40" fill="none">
          <path
            d="M10 7V30H30"
            stroke="currentColor"
            strokeWidth="4"
            strokeLinecap="round"
            strokeLinejoin="round"
          />
          <circle cx="10" cy="7" r="3" fill="currentColor" />
          <circle cx="30" cy="30" r="3" fill="currentColor" />
          <path
            d="M13 10L29 16V27"
            stroke="currentColor"
            strokeWidth="1.5"
            strokeDasharray="2 3"
            opacity="0.6"
          />
        </svg>
      </div>

      <span className="lockyn-wordmark">LOCKYN</span>
    </div>
  );
}

export default function Navbar() {
  const [menuOpen, setMenuOpen] = useState(false);

  function closeMenu() {
    setMenuOpen(false);
  }

  return (
    <header className="site-header">
      <nav className="navbar container" aria-label="Main navigation">
        <a href="#home" className="brand-link" onClick={closeMenu}>
          <LockynLogo />
        </a>

        <button
          className="mobile-menu-toggle"
          type="button"
          aria-label={menuOpen ? "Close menu" : "Open menu"}
          aria-expanded={menuOpen}
          aria-controls="primary-navigation"
          onClick={() => setMenuOpen(!menuOpen)}
        >
          <span />
          <span />
          <span />
        </button>

        <div
          id="primary-navigation"
          className={`navbar-links ${menuOpen ? "is-open" : ""}`}
        >
          <a href="#platform" onClick={closeMenu}>
            Platform
          </a>

          <a href="#security" onClick={closeMenu}>
            Security
          </a>

          <a href="#how-it-works" onClick={closeMenu}>
            How It Works
          </a>

          <a
            href="#get-started"
            className="btn btn-primary navbar-cta"
            onClick={closeMenu}
          >
            Get Started
            <span aria-hidden="true">↗</span>
          </a>
        </div>
      </nav>
    </header>
  );
}
