
import React from 'react'
import { createRoot } from 'react-dom/client'
import { BrowserRouter } from 'react-router-dom'
import App from './App'
import './index.css'
import { registerSW } from 'virtual:pwa-register'

const updateSW = registerSW({
  onNeedRefresh() { /* show UI prompt to refresh */ },
  onOfflineReady() { /* optional: show toast "App ready for offline" */ },
})

createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <BrowserRouter>
      <App updateSW={updateSW} />
    </BrowserRouter>
  </React.StrictMode>
)
