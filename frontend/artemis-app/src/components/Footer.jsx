import BrandMark from './BrandMark';

function Footer() {
  return (
    <footer>
      <div className="wrap">
        <div className="footer-grid">
          <div className="footer-brand">
            <BrandMark size={26} />
            <span style={{ fontFamily: "'Fraunces', serif", fontWeight: 700 }}>
              Artemis
            </span>
          </div>
          <div className="footer-links">
            <a href="#mission">About Us</a>
            <a href="#features">Features</a>
            <a href="#screens">Screenshots</a>
            <a href="#">Privacy Policy</a>
          </div>
        </div>
        <div className="footer-copy">
          A college project — Artemis, your pocket health assistant.
        </div>
      </div>
    </footer>
  );
}

export default Footer;
