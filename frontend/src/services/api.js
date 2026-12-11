import axios from 'axios'

const api = axios.create({
  // Keep the API on the same host as the page so the session cookie is
  // treated as same-site in local development.
  baseURL: `${window.location.protocol}//${window.location.hostname}:5001/api`,
  withCredentials: true,
})

export default api
