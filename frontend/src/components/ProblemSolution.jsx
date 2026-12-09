
import { useEffect, useRef, useState } from "react";
import "../styles/problem-solution.css";

const problems = [
  {
    number: "01",
    title: "Scattered Knowledge",
    description:
      "Important information lives across documents, making answers difficult to find.",
  },
  {
    number: "02",
    title: "Access Without Boundaries",
    description:
      "Traditional search experiences may not understand who should access which documents.",
  },
  {
    number: "03",
    title: "Hours Lost Searching",
    description:
      "Teams spend valuable time manually searching through files instead of using information.",
  },
];

const solutions = [
  {
    number: "01",
    title: "Intelligent Retrieval",
    description:
      "Find relevant information using semantic document search.",
  },
  {
    number: "02",
    title: "Controlled Access",
    description:
      "Retrieve documents according to user roles and department permissions.",
  },
  {
    number: "03",
    title: "Private AI Answers",
    description:
      "Generate answers locally using accessible document context.",
  },
];

export default function ProblemSolution() {
  const sectionRef = useRef(null);
  const [visible, setVisible] = useState(false);

  useEffect(() => {
    const observer = new IntersectionObserver(
      ([entry]) => {
        if (entry.isIntersecting) {
          setVisible(true);
          observer.disconnect();
        }
      },
      { threshold: 0.12 }
    );

    const section = sectionRef.current;

    if (section) {
      observer.observe(section);
    }

    return () => observer.disconnect();
  }, []);

  return (
    <section
      id="security"
      ref={sectionRef}
      className={`problem-section ${visible ? "is-visible" : ""}`}
    >
      <div className="container">
        <div className="problem-heading">
          <span className="problem-eyebrow">
            THE PROBLEM WE SOLVE
          </span>

          <h2>
            Information is everywhere.
            <br />
            <span>Access shouldn't be.</span>
          </h2>

          <p>
            Organizations need intelligent answers,
            without compromising who gets to see
            the information behind them.
          </p>
        </div>

        <div className="problem-comparison">
          <div className="comparison-panel comparison-before">
            <div className="comparison-header">
              <span className="comparison-icon">×</span>

              <div>
                <span className="comparison-label">
                  THE CHALLENGE
                </span>
                <h3>Without LOCKYN</h3>
              </div>
            </div>

            <div className="comparison-items">
              {problems.map((item) => (
                <div
                  className="comparison-item"
                  key={item.number}
                >
                  <span className="item-number">
                    {item.number}
                  </span>

                  <div>
                    <h4>{item.title}</h4>
                    <p>{item.description}</p>
                  </div>
                </div>
              ))}
            </div>
          </div>

          <div className="comparison-panel comparison-after">
            <div className="comparison-header">
              <span className="comparison-icon">✓</span>

              <div>
                <span className="comparison-label">
                  THE SOLUTION
                </span>
                <h3>With LOCKYN</h3>
              </div>
            </div>

            <div className="comparison-items">
              {solutions.map((item) => (
                <div
                  className="comparison-item"
                  key={item.number}
                >
                  <span className="item-number">
                    {item.number}
                  </span>

                  <div>
                    <h4>{item.title}</h4>
                    <p>{item.description}</p>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>

        <div className="problem-footer">
          <span className="problem-footer-line" />
          <p>
            THE RIGHT KNOWLEDGE.
            <span> THE RIGHT PEOPLE.</span>
          </p>
          <span className="problem-footer-line" />
        </div>
      </div>
    </section>
  );
}
