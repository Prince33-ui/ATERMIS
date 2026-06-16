const SCREENS = [
  { tag: 'Home', name: "Today's overview", caption: 'Home Screen' },
  { tag: 'AI Insight', name: 'Symptom diagnosis', caption: 'Symptom Diagnosis' }, 
   { tag: 'Heart', name: 'Heartbeat tracking', caption: 'Heartbeat Tracking' },
  { tag: 'Lab', name: 'Report analysis', caption: 'Lab Report Analysis' },
  { tag: 'Sleep', name: 'Wind-down player', caption: 'Sleep & Relaxation' },
  { tag: 'Mind', name: 'Mental health tools', caption: 'Mental Health' },
  { tag: 'Emergency', name: 'First-aid chat', caption: 'First Aid' },
];

function Screenshots() {
  return (
    <section className="screens" id="screens">
      <div className="wrap">
        <div className="screens-head">
          <span className="label">App Experience</span>
          <h2 style={{ marginTop: 14 }}>Built to feel calm, even in a crisis.</h2>
          <p>A look at Artemis's interface — designed for seamless health management, from daily tracking to emergencies.</p>
        </div>

        <div className="scroller">
          {SCREENS.map((s) => (
            <div className="screen-card" key={s.caption}>
              <div className="screen-frame">
                <div className="sf-inner">
                  <span className="sf-tag">{s.tag}</span>
                  <span className="sf-name">{s.name}</span>
                </div>
              </div>
              <div className="sc-caption">{s.caption}</div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}

export default Screenshots;
