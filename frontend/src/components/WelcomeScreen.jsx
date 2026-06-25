import BrandMark from './BrandMark';

function WelcomeScreen({ onContinue }) {
  return (
    <div className="welcome-screen">
      <div className="welcome-bg-circles">
        <span className="wc1" />
        <span className="wc2" />
        <span className="wc3" />
      </div>

      <div className="welcome-content">
        <div className="welcome-logo">
          <BrandMark size={72} stroke="#FAFAF7" />
        </div>

        <p className="welcome-label label">Your personal health companion</p>
        <h1 className="welcome-title">Artemis</h1>
        <p className="welcome-tagline">
          Smart diagnostics, first aid, and wellness tools —<br />
          all in one place.
        </p>

        <button className="welcome-cta" onClick={onContinue}>
          Continue with Artemis
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round">
            <path d="M5 12h14M12 5l7 7-7 7" />
          </svg>
        </button>
      </div>
    </div>
  );
}

export default WelcomeScreen;
