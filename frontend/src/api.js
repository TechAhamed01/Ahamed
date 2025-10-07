import axios from 'axios'

const API_BASE = import.meta.env.VITE_API_BASE || 'http://localhost:8000/api'

export const api = axios.create({
  baseURL: API_BASE,
  timeout: 8000,
})

export const fetchArticles = (params) => api.get('/articles/', { params }).then(r => r.data)
export const fetchArticle = (slug) => api.get(`/articles/${slug}/`).then(r => r.data)
