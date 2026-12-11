
import { Routes, Route, Link } from "react-router-dom";
import Dashboard from "./pages/Dashboard";
import Navbar from "./components/Navbar";
import DocumentNetwork from "./components/DocumentNetwork";
import ProblemSolution from "./components/ProblemSolution";
import Login from "./pages/Login";
import Chat from "./pages/Chat";
import Documents from "./pages/Documents";

// Existing landing page
function Home() {
  return (
    <>
      <Navbar />

      <main id="home">
        {/* Hero Section */}
        <section
          className="container"
          style={{
            paddingTop: "170px",
            paddingBottom: "55px",
            textAlign: "center",
          }}
        >
          <p
            className="animate-fade-up"
            style={{
              color: "#999",
              letterSpacing: "3px",
              fontSize: "11px",
              fontWeight: 700,
            }}
          >
            INTRODUCING LOCKYN
          </p>

          <h1
            className="animate-fade-up"
            style={{
              fontSize: "clamp(46px, 7vw, 92px)",
              lineHeight: 1.06,
              margin: "25px 0",
            }}
          >
            Your knowledge.
            <br />
            <span style={{ color: "#777" }}>
              Your rules.
            </span>
          </h1>

          <p
            style={{
              color: "#aaa",
              fontSize: "clamp(14px, 2vw, 17px)",
              lineHeight: 1.8,
              maxWidth: "570px",
              margin: "0 auto 32px",
            }}
          >
            Meet secure document intelligence.
            Ask anything. Access only what you are
            authorized to see.
          </p>

          {/* Functional Get Started navigation */}
          <Link className="btn btn-primary" to="/login">
            Get Started
            <span aria-hidden="true">↗</span>
          </Link>
        </section>

        {/* Existing animated network */}
        <section
          className="container"
          id="platform"
          style={{ paddingBottom: "100px" }}
        >
          <DocumentNetwork />
        </section>

        {/* Existing comparison section */}
        <ProblemSolution />
      </main>
    </>
  );
}

// Main routing configuration
export default function App() {
  return (
    <Routes>
      <Route path="/" element={<Home />} />
      <Route path="/login" element={<Login />} />
      <Route path="/dashboard" element={<Dashboard />} />
      <Route path="/documents" element={<Documents />} />
      <Route path="/chat" element={<Chat />} />
    </Routes>
  );
}
