import React, { createContext, useEffect, useState } from 'react'

export const AuthContext = createContext()

export function AuthProvider({ children }){
  const [token, setToken] = useState(() => localStorage.getItem('ai_resume_token'))

  useEffect(() => {
    if (token) {
      localStorage.setItem('ai_resume_token', token)
    } else {
      localStorage.removeItem('ai_resume_token')
    }
  }, [token])

  return <AuthContext.Provider value={{ token, setToken }}>{children}</AuthContext.Provider>
}
