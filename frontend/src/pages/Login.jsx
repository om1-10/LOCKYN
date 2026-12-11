
import { useState } from "react";
import { Link } from "react-router-dom";
import "../styles/login.css";

export default function Login() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [showPassword, setShowPassword] = useState(false);

  function handleSubmit(event) {
    event.preventDefault();

    // FastAPI JWT authentication will be connected later.
    // Do not log passwords or access tokens.
    console.log("Login form submitted");
  }

  return (
    <main className="login-page">
      <div className="login-glow" aria-hidden="true" />
      <div className="login-grid" aria-hidden="true" />

      <div className="login-container">
        {/* HEADER */}
        <header className="login-header">
          <Link to="/" className="login-brand">
            <span className="login-brand-icon" aria-hidden="true">
              <svg viewBox="0 0 40 40" fill="none">
                <path
                  d="M10 7V30H30"
                  stroke="currentColor"
                  strokeWidth="4"
                  strokeLinecap="round"
                  strokeLinejoin="round"
                />

                <circle
                  cx="10"
                  cy="7"
                  r="3"
                  fill="currentColor"
                />

                <circle
                  cx="30"
                  cy="30"
                  r="3"
                  fill="currentColor"
                />

                <path
                  d="M13 10L29 16V27"
                  stroke="currentColor"
                  strokeWidth="1.5"
                  strokeDasharray="2 3"
                />
              </svg>
            </span>

            <span>LOCKYN</span>
          </Link>

          <Link to="/" className="login-back">
            <span aria-hidden="true">←</span>
            {" "}Back to website
          </Link>
        </header>

        {/* MAIN LOGIN CONTENT */}
        <section className="login-content">

          {/* LEFT SIDE */}
          <div className="login-heading">
            <div className="login-badge">
              <span className="login-badge-dot" />
              AUTHORIZED PERSONNEL ONLY
            </div>

            <h1>
              Welcome
              <br />
              <span>back.</span>
            </h1>

            <p>
              Sign in to access your secure document
              intelligence workspace.
            </p>
          </div>

          {/* RIGHT SIDE - LOGIN CARD */}
          <form
            className="login-card"
            onSubmit={handleSubmit}
          >
            <div className="login-card-header">
              <span
                className="login-card-icon"
                aria-hidden="true"
              >
                <svg viewBox="0 0 24 24" fill="none">
                  <rect
                    x="4"
                    y="10"
                    width="16"
                    height="11"
                    rx="2"
                    stroke="currentColor"
                    strokeWidth="1.5"
                  />

                  <path
                    d="M8 10V7a4 4 0 0 1 8 0v3"
                    stroke="currentColor"
                    strokeWidth="1.5"
                  />
                </svg>
              </span>

              <div>
                <h2>Secure sign in</h2>
                <p>Enter your account credentials.</p>
              </div>
            </div>

            {/* EMAIL FIELD */}
            <div className="login-field">
              <label htmlFor="login-email">
                EMAIL ADDRESS
              </label>

              <input
                id="login-email"
                type="email"
                autoComplete="username"
                placeholder="you@organization.com"
                value={email}
                onChange={(event) =>
                  setEmail(event.target.value)
                }
                required
              />
            </div>

            {/* PASSWORD FIELD */}
            <div className="login-field">
              <label htmlFor="login-password">
                PASSWORD
              </label>

              <div className="login-password-wrap">
                <input
                  id="login-password"
                  type={
                    showPassword
                      ? "text"
                      : "password"
                  }
                  autoComplete="current-password"
                  placeholder="Enter your password"
                  value={password}
                  onChange={(event) =>
                    setPassword(event.target.value)
                  }
                  required
                />

                <button
                  type="button"
                  className="login-eye"
                  aria-label={
                    showPassword
                      ? "Hide password"
                      : "Show password"
                  }
                  aria-pressed={showPassword}
                  onClick={() =>
                    setShowPassword(!showPassword)
                  }
                >
                  {showPassword ? "Hide" : "Show"}
                </button>
              </div>
            </div>

            {/* REAL LOGIN BUTTON - API PENDING */}
            <button
              type="submit"
              className="login-submit"
            >
              Access Workspace
              <span aria-hidden="true">↗</span>
            </button>

            {/* DEMO WORKSPACE SECTION */}
            <div className="login-demo-separator">
              <span />
              <small>OR</small>
              <span />
            </div>

            <Link
              to="/dashboard"
              className="login-demo-button"
            >
              Explore Demo Workspace
              <span aria-hidden="true">↗</span>
            </Link>

            <p className="login-demo-disclaimer">
              Preview only. No authentication or live
              document access.
            </p>

            {/* SECURITY NOTE */}
            <p className="login-security-note">
              <span aria-hidden="true">◆</span>
              PROTECTED BY ROLE-BASED ACCESS CONTROL
            </p>
          </form>
        </section>

        {/* FOOTER */}
        <footer className="login-footer">
          <span>
            © {new Date().getFullYear()} LOCKYN
          </span>

          <span>
            PRIVATE KNOWLEDGE. CONTROLLED ACCESS.
          </span>
        </footer>
      </div>
    </main>
  );
}
