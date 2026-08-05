import api from './api'

export const registerUser = (payload) => api.post('/auth/register', payload)
export const loginUser = (payload) => api.post('/auth/login', payload)
export const googleSignIn = (payload) => api.post('/auth/google', payload)
export const requestPasswordReset = (payload) => api.post('/auth/forgot', payload)
export const resetPassword = (payload) => api.post('/auth/reset', payload)
