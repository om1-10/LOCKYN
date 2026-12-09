
import Navbar from "./components/Navbar";
import DocumentNetwork from "./components/DocumentNetwork";
import ProblemSolution from "./components/ProblemSolution";

function App() {
  return (
    <>
      {/* LOCKYN Navigation */}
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

          <a
            className="btn btn-primary"
            href="#get-started"
          >
            Get Started
            <span aria-hidden="true">↗</span>
          </a>
        </section>

        {/* Animated Secure Document Network */}
        <section
          className="container"
          id="platform"
          style={{
            paddingBottom: "100px",
          }}
        >
          <DocumentNetwork />
        </section>

        {/* Problem vs Solution Section */}
        <ProblemSolution />
      </main>
    </>
  );
}

export default App;
