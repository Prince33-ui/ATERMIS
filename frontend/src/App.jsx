import { useState } from 'react';
import Login from './components/Login';
import WelcomeScreen from './components/WelcomeScreen';
import Navbar from './components/Navbar';
import Hero from './components/Hero';
import Mission from './components/Mission';
import Features from './components/Features';
import Screenshots from './components/Screenshots';
import CTA from './components/CTA';
import Footer from './components/Footer';
import './App.css';

function App() {
  const [screen, setScreen] = useState('login');

  if (screen === 'login') {
    return <Login onLogin={() => setScreen('welcome')} />;
  }

  if (screen === 'welcome') {
    return <WelcomeScreen onContinue={() => setScreen('main')} />;
  }

  return (
    <>
      <Navbar />
      <Hero />
      <Mission />
      <Features />
      <Screenshots />
      <CTA />
      <Footer />
    </>
  );
}

export default App;
