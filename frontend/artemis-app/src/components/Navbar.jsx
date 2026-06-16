import BrandMark from './BrandMark';

function Navbar() {
  return (
    <nav>
      <div className="nav-inner">
        <div className="brand">
          <BrandMark />
          Artemis
        </div>
        <div className="nav-links">
          <a href="#mission">About</a>
          <a href="#features">Features</a>
          <a href="#screens">Screenshots</a>
        </div>
        <a href="#cta" className="nav-cta">
          Try the demo
        </a>
      </div>
    </nav>
  );
}

export default Navbar;
