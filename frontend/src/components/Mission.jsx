function Mission() {
  return (
    <section className="mission" id="mission">
      <div className="wrap mission-grid">
        <div>
          <span className="label">Our Mission</span>
          <h2 style={{ marginTop: 14 }}>
            To build an AI chatbot that analyzes user symptoms and predicts diseases using machine learning, achieving at least 85% accuracy on validation datasets.
          </h2>
        </div>

        <div className="mission-copy">
          <p>
            Artemis started as a college project with a simple question: why
            does healthcare technology so rarely fit the way people actually
            live? We combined technical coursework with user research to
            design an app that addresses real problems, not a generic
            template with the labels swapped out.
          </p>
          <p>
            From lab reports formatted the way local clinics write them, to
            first-aid guidance that works without a hospital nearby, every
            feature starts from a real use case rather than a feature
            checklist.
          </p>

          <div className="made-for">
            <svg viewBox="0 0 24 24" fill="none">
              <path d="M12 2L3 7v6c0 5 4 8 9 9 5-1 9-4 9-9V7l-9-5z" stroke="#1E5F56" strokeWidth="1.6" />
            </svg>
            <div>
              <div className="mf-title">Built as a artemis</div>
              <div className="mf-sub">Designed, researched, and engineered end to end</div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}

export default Mission;
