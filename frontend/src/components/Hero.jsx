function Hero() {
  return (
    <section className="hero">
      <svg
        className="topo"
        viewBox="0 0 1160 560"
        preserveAspectRatio="none"
        xmlns="http://www.w3.org/2000/svg"
      >
        <path
          d="M0 420 L120 360 L220 400 L300 300 L380 340 L460 220 L540 280 L620 160 L700 240 L780 200 L860 280 L960 230 L1160 320 L1160 560 L0 560 Z"
          fill="none"
          stroke="#2D8C7F"
          strokeWidth="1"
          opacity="0.5"
        />
        <path
          d="M0 460 L130 410 L240 440 L320 360 L400 390 L480 290 L560 340 L640 240 L720 300 L800 270 L880 330 L980 290 L1160 360"
          fill="none"
          stroke="#2D8C7F"
          strokeWidth="1"
          opacity="0.35"
        />
        <path
          d="M0 500 L150 460 L260 480 L340 420 L420 440 L500 360 L580 400 L660 320 L740 360 L820 340 L900 380 L1000 350 L1160 400"
          fill="none"
          stroke="#2D8C7F"
          strokeWidth="1"
          opacity="0.22"
        />
      </svg>

      <div className="wrap hero-inner">
        <div>
          <span className="eyebrow">
            <span className="dot"></span>
            <span className="label" style={{ color: 'var(--teal-deep)' }}>
              A college capstone project
            </span>
          </span>

          <h1>
            Healthcare that fits <em>in your pocket,</em> not a waiting room.
          </h1>

          <p className="lede">
            Artemis brings an AI symptom checker, lab report analysis, period
            tracking, first-aid guidance, and mental health tools into one
            app — designed around how people actually seek care.
          </p>

          <div className="hero-actions">
            <a href="#cta" className="btn-primary">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none">
                <path d="M5 13l4 4L19 7" stroke="#fff" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round" />
              </svg>
              Try the live demo
            </a>
            <a href="#features" className="btn-secondary">
              Explore features
            </a>
          </div>

          <div className="hero-stats">
            <div>
              <div className="stat-num">6</div>
              <div className="stat-label">Health tools, one app</div>
            </div>
            <div>
              <div className="stat-num">AI</div>
              <div className="stat-label">Symptom &amp; lab insight</div>
            </div>
            <div>
              <div className="stat-num">24/7</div>
              <div className="stat-label">First-aid chat support</div>
            </div>
          </div>
        </div>

        <div className="phone-stack">
          <div className="phone phone-back">
            <div className="phone-screen" style={{ background: '#16221F' }}>
              <div className="ps-header">
                <span className="label">First Aid</span>
                <h4>CPR guidance, live</h4>
              </div>
              <div className="ps-card">
                <div className="row">
                  <span className="pill">URGENT</span>
                </div>
                <h5>Step 3 of 6</h5>
                <p>Tilt the head back gently to open the airway.</p>
              </div>
            </div>
          </div>

          <div className="phone phone-front">
            <div className="phone-screen">
              <div className="ps-header">
                <span className="label">Symptom Check</span>
                <h4>What's going on?</h4>
              </div>
              <div className="ps-card">
                <div className="row">
                  <span className="pill">AI MATCH</span>
                </div>
                <h5>Likely: Seasonal flu</h5>
                <p>3 possible conditions found · rest &amp; fluids advised</p>
              </div>
              <div className="ps-card">
                <div className="row">
                  <span className="pill">NEXT STEP</span>
                </div>
                <h5>See a doctor if fever &gt; 3 days</h5>
                <p>Based on your reported symptoms</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}

export default Hero;
