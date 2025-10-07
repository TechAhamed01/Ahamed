import React, { useEffect, useState } from 'react'
import { useParams, Link } from 'react-router-dom'
import { fetchArticle } from '../api'

export default function ArticleView() {
  const { slug } = useParams()
  const [article, setArticle] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    let cancelled = false
    setLoading(true)
    setError(null)
    
    fetchArticle(slug)
      .then(data => {
        if (!cancelled) setArticle(data)
      })
      .catch(err => {
        console.error(err)
        if (!cancelled) setError('Article not found or failed to load')
      })
      .finally(() => !cancelled && setLoading(false))
    
    return () => { cancelled = true }
  }, [slug])

  if (loading) return <div className="loading">Loading article...</div>
  if (error) return <div className="error">{error}</div>
  if (!article) return <div className="error">Article not found</div>

  return (
    <article className="article-view">
      {/* Floating Orbs */}
      <div className="floating-orb floating-orb-1"></div>
      <div className="floating-orb floating-orb-2"></div>
      <div className="floating-orb floating-orb-3"></div>
      
      <Link to="/" className="back-link">
        ← Back to articles
      </Link>
      
      <div className="article-content-wrapper">
        <header className="article-header">
          <h1>{article.title}</h1>
          <div className="article-meta">
            <time>{new Date(article.published_at).toLocaleDateString('en-US', {
              year: 'numeric',
              month: 'long',
              day: 'numeric'
            })}</time>
            {article.tags && article.tags.length > 0 && (
              <div className="article-tags">
                {article.tags.map((tag, index) => (
                  <span key={index} className="tag">#{tag}</span>
                ))}
              </div>
            )}
          </div>
          {article.summary && (
            <p className="article-summary">{article.summary}</p>
          )}
        </header>

        {article.featured_image && (
          <img 
            src={article.featured_image} 
            alt={article.title}
            className="featured-image"
          />
        )}

        <div className="article-content">
          {article.content.split('\n\n').map((paragraph, index) => (
            <p key={index}>{paragraph}</p>
          ))}
        </div>

        <footer className="article-footer">
          <p>Last updated: {new Date(article.updated_at).toLocaleDateString()}</p>
          <Link to="/" className="back-link-footer">
            ← Back to all articles
          </Link>
        </footer>
      </div>
    </article>
  )
}
