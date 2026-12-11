
import { Link, NavLink } from "react-router-dom";

export default function DashboardSidebar({
  isOpen,
  onClose,
}) {
  return (
    <>
      {isOpen && (
        <button
          className="sidebar-overlay"
          type="button"
          aria-label="Close navigation"
          onClick={onClose}
        />
      )}

      <aside
        className={`dashboard-sidebar ${
          isOpen ? "sidebar-open" : ""
        }`}
      >
        <Link
          to="/"
          className="sidebar-brand"
          onClick={onClose}
        >
          <span className="sidebar-logo">L</span>
          <span>LOCKYN</span>
        </Link>

        <div className="sidebar-workspace">
          <span className="sidebar-workspace-icon">
            ◈
          </span>

          <div>
            <strong>Intelligence Hub</strong>
            <small>Demo Workspace</small>
          </div>
        </div>

        <p className="sidebar-label">WORKSPACE</p>

        <nav className="sidebar-nav">
          <NavLink
            to="/dashboard"
            end
            onClick={onClose}
            className={({ isActive }) =>
              `sidebar-link ${
                isActive ? "active" : ""
              }`
            }
          >
            <span className="sidebar-link-icon">▦</span>
            Overview
          </NavLink>

         <NavLink
  to="/documents"
  onClick={onClose}
  className={({ isActive }) =>
    `sidebar-link ${isActive ? "active" : ""}`
  }
>
  <span className="sidebar-link-icon">▤</span>
  Documents
</NavLink>

          <NavLink
  to="/chat"
  onClick={onClose}
  className={({ isActive }) =>
    `sidebar-link ${isActive ? "active" : ""}`
  }
>
  <span className="sidebar-link-icon">◇</span>
  AI Chat
</NavLink>
        </nav>

        <div className="sidebar-bottom">
          <div className="sidebar-security">
            <span>◈</span>
            <div>
              <strong>Access Control</strong>
              <small>Backend integration pending</small>
            </div>
          </div>

          <Link
            to="/"
            className="sidebar-exit"
            onClick={onClose}
          >
            ← Back to Website
          </Link>
        </div>
      </aside>
    </>
  );
}
