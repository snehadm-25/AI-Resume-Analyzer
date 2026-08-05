import React from 'react'
import { Routes, Route, useLocation } from 'react-router-dom'
import Landing from './pages/Landing'
import Dashboard from './pages/Dashboard'
import Login from './pages/Login'
import Register from './pages/Register'
import Profile from './pages/Profile'
import ProtectedRoute from './pages/ProtectedRoute'
import Navbar from './components/Navbar'
import { ToastProvider } from './context/ToastContext'

export default function App(){
  const location = useLocation()
  // Hide Navbar on Landing, Login, and Register pages
  const hideNavbarPaths = ['/', '/login', '/register']
  const showNavbar = !hideNavbarPaths.includes(location.pathname)

  return (
    <ToastProvider>
      {showNavbar && <Navbar />}
      <Routes>
        <Route path='/' element={<Landing />} />
        <Route path='/login' element={<Login />} />
        <Route path='/register' element={<Register />} />
        <Route path='/dashboard' element={<ProtectedRoute><Dashboard /></ProtectedRoute>} />
        <Route path='/profile' element={<ProtectedRoute><Profile /></ProtectedRoute>} />
      </Routes>
    </ToastProvider>
  )
}
