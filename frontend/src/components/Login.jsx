import { useState } from 'react';
import BrandMark from './BrandMark';

function Login({ onLogin }) {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [location, setLocation] = useState('');
  const [locStatus, setLocStatus] = useState('idle'); // idle | loading | success | error | denied

  async function detectLocation() {
    if (!navigator.geolocation) {
      setLocStatus('error');
      return;
    }
    setLocStatus('loading');
    navigator.geolocation.getCurrentPosition(
      async ({ coords }) => {
        try {
          const res = await fetch(
            `https://nominatim.openstreetmap.org/reverse?lat=${coords.latitude}&lon=${coords.longitude}&format=json`,
            { headers: { 'Accept-Language': 'en' } }
          );
          const data = await res.json();
          const addr = data.address;
          const place =
            addr.city || addr.town || addr.village || addr.county || addr.state || 'Unknown';
          const country = addr.country || '';
          setLocation(`${place}${country ? ', ' + country : ''}`);
          setLocStatus('success');
        } catch {
          setLocStatus('error');
        }
      },
      () => setLocStatus('denied')
    );
  }

  function handleSubmit(e) {
    e.preventDefault();
    onLogin();
  }

  return (
    <div className="login-page">
      <div className="login-card">
        <div className="login-brand">
          <BrandMark size={44} stroke="#FAFAF7" />
          <span className="login-brand-name">Artemis</span>
        </div>

        <div className="login-header">
          <h2 className="login-title">Welcome back</h2>
          <p className="login-sub">Sign in to your Artemis account</p>
        </div>

        <form className="login-form" onSubmit={handleSubmit}>
          <div className="login-field">
            <label htmlFor="email">Email</label>
            <input
              id="email"
              type="email"
              placeholder="you@example.com"
              value={email}
              onChange={e => setEmail(e.target.value)}
              required
            />
          </div>

          <div className="login-field">
            <label htmlFor="password">Password</label>
            <input
              id="password"
              type="password"
              placeholder="••••••••"
              value={password}
              onChange={e => setPassword(e.target.value)}
              required
            />
          </div>

          <div className="login-field">
            <label htmlFor="location">Current Location</label>
            <div className="login-location-row">
              <input
                id="location"
                type="text"
                placeholder="Enter or detect your location"
                value={location}
                onChange={e => { setLocation(e.target.value); setLocStatus('idle'); }}
              />
              <button
                type="button"
                className="login-loc-btn"
                onClick={detectLocation}
                disabled={locStatus === 'loading'}
                title="Detect my location"
              >
                {locStatus === 'loading' ? (
                  <span className="login-loc-spinner" />
                ) : (
                  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round">
                    <circle cx="12" cy="12" r="3" />
                    <path d="M12 2v3M12 19v3M2 12h3M19 12h3" />
                    <path d="M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8z" />
                  </svg>
                )}
              </button>
            </div>
            {locStatus === 'denied' && (
              <span className="login-loc-msg login-loc-error">Location access denied. Please enter manually.</span>
            )}
            {locStatus === 'error' && (
              <span className="login-loc-msg login-loc-error">Could not detect location. Please enter manually.</span>
            )}
            {locStatus === 'success' && (
              <span className="login-loc-msg login-loc-success">Location detected.</span>
            )}
          </div>

          <button type="submit" className="btn-primary login-btn">
            Sign in
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round">
              <path d="M5 12h14M12 5l7 7-7 7" />
            </svg>
          </button>
        </form>

        <p className="login-footer-text">
          Don't have an account? <a href="#">Sign up</a>
        </p>
      </div>
    </div>
  );
}

export default Login;
