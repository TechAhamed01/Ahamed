
import React, { useEffect, useState } from 'react'
import { Routes, Route, Link, useLocation } from 'react-router-dom'
import ArticleList from './pages/ArticleList'
import ArticleView from './pages/ArticleView'
import './App.css'

function App({ updateSW }) {
  const [deferredPrompt, setDeferredPrompt] = useState(null)
  const [isOffline, setIsOffline] = useState(!navigator.onLine)
  const [isMobile, setIsMobile] = useState(window.innerWidth <= 768)
  const location = useLocation()
  const isHomePage = location.pathname === '/'

  useEffect(() => {
    function onBeforeInstall(e) {
      e.preventDefault()
      setDeferredPrompt(e)
    }
    function onOnline() { setIsOffline(false) }
    function onOffline() { setIsOffline(true) }
    function onResize() { 
      setIsMobile(window.innerWidth <= 768)
    }

    window.addEventListener('beforeinstallprompt', onBeforeInstall)
    window.addEventListener('online', onOnline)
    window.addEventListener('offline', onOffline)
    window.addEventListener('resize', onResize)
    
    return () => {
      window.removeEventListener('beforeinstallprompt', onBeforeInstall)
      window.removeEventListener('online', onOnline)
      window.removeEventListener('offline', onOffline)
      window.removeEventListener('resize', onResize)
    }
  }, [])

  const promptInstall = async () => {
    if (!deferredPrompt) return
    deferredPrompt.prompt()
    const choice = await deferredPrompt.userChoice
    setDeferredPrompt(null)
  }

  return (
    <div className="app-shell">
      <header className="app-header">
        <Link to="/" className="header-brand">
          <h1>DailyPulse</h1>
          <span className="header-tagline">Your World, Today</span>
        </Link>
        
        <nav className="header-nav">
          {deferredPrompt && (
            <button onClick={promptInstall} className="install-btn">
              📱 Install App
            </button>
          )}
          
          <div className="online-status">
            {isOffline ? (
              <span className="status offline">⚫ Offline</span>
            ) : (
              <span className="status online">🟢 Online</span>
            )}
          </div>
        </nav>
      </header>

      {isOffline && (
        <div className="offline-banner">
          ⚠️ You are offline — showing cached content
        </div>
      )}

      <main className={`main-content ${location.pathname === '/' ? 'article-list-container' : 'article-view-container'}`}>
        <Routes>
          <Route path="/" element={<ArticleList />} />
          <Route path="/article/:slug" element={<ArticleView />} />
        </Routes>
      </main>

      <footer className="app-footer">
        <div className="footer-content">
          <div className="footer-section">
            <h3>DailyPulse</h3>
            <p>Bringing you the latest news and stories from around the world.</p>
          </div>
          
          <div className="footer-section">
            <h4>Stay Connected</h4>
            <div className="social-links">
              <a href="#" aria-label="Twitter">🐦</a>
              <a href="#" aria-label="Facebook">📱</a>
              <a href="#" aria-label="LinkedIn">💼</a>
            </div>
          </div>
          
          <div className="footer-section">
            <h4>Quick Links</h4>
            <Link to="/">Home</Link>
            <a href="#about">About</a>
            <a href="#contact">Contact</a>
          </div>
        </div>
        
        <div className="footer-bottom">
          <p>© 2024 DailyPulse. All rights reserved.</p>
          <p>Crafted with ❤️ for news enthusiasts</p>
        </div>
      </footer>
    </div>
  )
}

export default App

