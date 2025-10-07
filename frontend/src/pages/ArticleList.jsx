import React, { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { fetchArticles } from '../api'

export default function ArticleList() {
  const [articles, setArticles] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    let cancelled = false
    setLoading(true)
    setError(null)
    
    fetchArticles()
      .then(data => {
        if (!cancelled) {
          setArticles(data)
        }
      })
      .catch(err => {
        console.error('Failed to fetch articles:', err)
        if (!cancelled) {
          setError('Failed to load articles. Please try again later.')
        }
      })
      .finally(() => {
        if (!cancelled) setLoading(false)
      })
    
    return () => { cancelled = true }
  }, [])

  if (loading) {
    return (
      <div className="loading fade-in">
        <div className="loading-spinner"></div>
        Loading latest news...
      </div>
    )
  }
  
  if (error) {
    return (
      <div className="error fade-in">
        <h2>Oops! Something went wrong</h2>
        <p>{error}</p>
        <button 
          onClick={() => window.location.reload()} 
          className="retry-button"
        >
          Try Again
        </button>
      </div>
    )
  }

  return (
    <div className="fade-in">
      <header className="page-header">
        <h2>Latest News & Stories</h2>
        <p>Stay informed with the latest breaking news and in-depth articles</p>
      </header>
      
      {articles.length === 0 ? (
        <div className="no-articles">
          <h3>No stories available</h3>
          <p>Check back later for the latest news updates!</p>
        </div>
      ) : (
        <div className="article-list">
          {articles.map((article, index) => (
            <Link 
              to={`/article/${article.slug}`} 
              key={article.id} 
              className="article-card slide-up"
              style={{ animationDelay: `${index * 0.1}s` }}
            >
              {article.featured_image && (
                <img 
                  src={article.featured_image} 
                  alt={article.title}
                  className="article-image"
                  loading="lazy"
                  onError={(e) => {
                    e.target.style.display = 'none';
                  }}
                  style={{
                    aspectRatio: '16/9',
                    objectFit: 'cover'
                  }}
                />
              )}
              
              <div className="article-content">
                <h3 className="article-title">{article.title}</h3>
                
                {article.summary && (
                  <p className="article-summary">{article.summary}</p>
                )}
                
                <div className="article-meta">
                  <time className="article-date">
                    {new Date(article.published_at).toLocaleDateString('en-US', {
                      year: 'numeric',
                      month: 'short',
                      day: 'numeric'
                    })}
                  </time>
                  
                  <span className="read-more">
                    Read More →
                  </span>
                </div>
              </div>
            </Link>
          ))}
        </div>
      )}
      
      {articles.length > 0 && (
        <div className="articles-footer">
          <p>{articles.length} article{articles.length !== 1 ? 's' : ''} available</p>
        </div>
      )}
    </div>
  )
}
