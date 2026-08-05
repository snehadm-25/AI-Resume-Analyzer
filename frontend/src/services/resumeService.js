import api from './api'

export const uploadResume = (formData, token) =>
  api.post('/resume/upload', formData, {
    headers: {
      Authorization: `Bearer ${token}`,
      'Content-Type': 'multipart/form-data'
    }
  })

export const analyzeResume = (payload, token) =>
  api.post('/resume/analyze', payload, {
    headers: {
      Authorization: `Bearer ${token}`
    }
  })

export const getHistory = (token) =>
  api.get('/resume/history', {
    headers: {
      Authorization: `Bearer ${token}`
    }
  })
