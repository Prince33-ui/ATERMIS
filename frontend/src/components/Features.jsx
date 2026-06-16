const FEATURES = [
  {
    title: 'Symptom Diagnosis',
    desc: 'Enter your symptoms and get AI-powered health insights with 3 possible conditions and suggested next steps.',
    icon: (
      <svg viewBox="0 0 24 24" fill="none">
        <path d="M12 21s-7-4.5-7-10.5A4.5 4.5 0 0 1 12 6a4.5 4.5 0 0 1 7 4.5C19 16.5 12 21 12 21z" stroke="currentColor" strokeWidth="1.6" />
        <path d="M9 11h2l1-2 1.5 4 1-2h1.5" stroke="currentColor" strokeWidth="1.4" strokeLinecap="round" />
      </svg>
    ),
  },
  {
    title: 'First Aid Service',
    desc: 'Emergency chat support with CPR guidance and first-aid tips to assist you during critical situations.',
    icon: (
      <svg viewBox="0 0 24 24" fill="none">
        <path d="M12 2v6m0 8v6M4.93 4.93l4.24 4.24m5.66 5.66l4.24 4.24M2 12h6m8 0h6M4.93 19.07l4.24-4.24m5.66-5.66l4.24-4.24" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" />
      </svg>
    ),
  },
  {
    title: 'Lab Report Analysis',
    desc: 'Upload or take a photo of your lab report and receive detailed analysis with personalized recommendations.',
    icon: (
      <svg viewBox="0 0 24 24" fill="none">
        <path d="M9 2h6v4H9V2zM9 6v14a2 2 0 0 0 2 2h2a2 2 0 0 0 2-2V6" stroke="currentColor" strokeWidth="1.6" />
        <path d="M9 14h6" stroke="currentColor" strokeWidth="1.6" />
      </svg>
    ),
  },
  {
    title: 'Heartbeat Tracking',
    desc: 'Track heartbeat patterns, log daily symptoms, and get personalized phase-wise guidance with a friendly AI chat.',
    icon: (
      <svg viewBox="0 0 24 24" fill="none">
        <circle cx="12" cy="12" r="9" stroke="currentColor" strokeWidth="1.6" />
        <path d="M12 7v5l3 3" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" />
      </svg>
    ),
  },
  {
    title: 'Mental Health Tools',
    desc: 'Track your mood, improve sleep, chat with a supportive AI, and build positive habits through daily activities.',
    icon: (
      <svg viewBox="0 0 24 24" fill="none">
        <path d="M12 21s-7-4.5-7-10.5A4.5 4.5 0 0 1 12 6a4.5 4.5 0 0 1 7 4.5C19 16.5 12 21 12 21z" stroke="currentColor" strokeWidth="1.6" />
      </svg>
    ),
  },
  {
    title: 'Cycle Guidance',
    desc: 'Detailed guidance on each of the 4 menstrual cycle phases with food, exercise, and lifestyle recommendations.',
    icon: (
      <svg viewBox="0 0 24 24" fill="none">
        <path d="M3 12a9 9 0 1 0 9-9" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" />
        <path d="M3 12l3-3M3 12l3 3" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" />
      </svg>
    ),
  },
];

function Features() {
  return (
    <section className="features" id="features">
      <div className="wrap">
        <div className="features-head">
          <span className="label">Comprehensive Health Features</span>
          <h2 style={{ marginTop: 14 }}>Six tools. One pocket health assistant.</h2>
          <p>Artemis offers a complete suite of health tools, designed for real-world use as a working prototype.</p>
        </div>

        <div className="feature-grid">
          {FEATURES.map((f) => (
            <div className="feature-card" key={f.title}>
              <div className="fc-icon">{f.icon}</div>
              <h3>{f.title}</h3>
              <p>{f.desc}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}

export default Features;
