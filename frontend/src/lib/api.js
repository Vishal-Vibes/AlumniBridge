import axios from 'axios';

const forwardedBackendOrigin = window.location.hostname.endsWith('-5173.app.github.dev')
  ? `https://${window.location.hostname.replace(/-5173\.app\.github\.dev$/, '-5000.app.github.dev')}`
  : 'http://localhost:5000';

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || `${forwardedBackendOrigin}/api/v1`,
  headers: { 'Content-Type': 'application/json' },
});

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('alumnibridge_access_token');
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

export default api;
