import React, { useEffect, useState } from 'react'

const BACKEND_URL = 'http://127.0.0.1:8000/classify'

export default function App() {
  const [tabInfo, setTabInfo] = useState({ url: '', title: '' })
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  useEffect(() => {
    // chrome.* APIs are only available in the extension context.
    if (typeof chrome !== 'undefined' && chrome.tabs) {
      chrome.tabs.query({ active: true, currentWindow: true }, (tabs) => {
        const t = tabs && tabs[0]
        if (t) {
          setTabInfo({ url: t.url || '', title: t.title || '' })
        }
      })
    } else {
      // For local dev (vite), e.g., allow manual testing
      setTabInfo({ url: window.location.href, title: document.title })
    }
  }, [])

  async function classify() {
    setLoading(true)
    setError(null)
    setResult(null)
    try {
      const resp = await fetch(BACKEND_URL, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(tabInfo),
      })
      if (!resp.ok) throw new Error(`Server error ${resp.status}`)
      const j = await resp.json()
      setResult(j)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div style={{ fontFamily: 'Arial, sans-serif', padding: 16, width: 360 }}>
      <h2>Predictive Tab Manager</h2>
      <div style={{ marginBottom: 8 }}>
        <strong>URL:</strong>
        <div style={{ fontSize: 12, color: '#333' }}>{tabInfo.url}</div>
      </div>
      <div style={{ marginBottom: 12 }}>
        <strong>Title:</strong>
        <div style={{ fontSize: 12, color: '#333' }}>{tabInfo.title}</div>
      </div>
      <button onClick={classify} disabled={loading} style={{ padding: '8px 12px' }}>
        {loading ? 'Classifying...' : 'Classify Current Context'}
      </button>

      {error && (
        <div style={{ marginTop: 12, color: 'red' }}>Error: {error}</div>
      )}

      {result && (
        <div style={{ marginTop: 12, padding: 12, border: '1px solid #ddd' }}>
          <div><strong>Predicted context:</strong> {result.context}</div>
          <div><strong>Confidence:</strong> {(result.confidence * 100).toFixed(0)}%</div>
          <div style={{ marginTop: 8 }}>{result.message}</div>
        </div>
      )}

      <div style={{ marginTop: 14, fontSize: 12, color: '#666' }}>
        Note: The backend server must be running at <code>http://127.0.0.1:8000</code>.
      </div>
    </div>
  )
}
