import React, { useContext } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { AuthContext } from '../context/AuthContext'

export default function Navbar() {
  const { token, setToken } = useContext(AuthContext)
  const navigate = useNavigate()

  const handleLogout = () => {
    setToken(null)
    navigate('/')
  }

  if (!token) return null // Don't render on public pages if we want landing page nav to be separate

  return (
    <nav className="bg-white border-b border-slate-200 sticky top-0 z-50">
      <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between h-16">
          <div className="flex">
            <Link to="/dashboard" className="flex-shrink-0 flex items-center">
              <span className="text-2xl font-bold text-slate-800 flex items-center gap-2">
                <span className="text-blue-600">❖</span> ResumeAI
              </span>
            </Link>
            <div className="ml-10 flex items-center space-x-8">
              <Link to="/dashboard" className="text-slate-600 hover:text-slate-900 px-3 py-2 rounded-md font-medium">Dashboard</Link>
            </div>
          </div>
          <div className="flex items-center space-x-4">
            <Link to="/profile" className="text-slate-600 hover:text-slate-900 px-3 py-2 rounded-md font-medium">Profile</Link>
            <button
              onClick={handleLogout}
              className="text-red-600 hover:text-red-800 px-3 py-2 rounded-md font-medium transition"
            >
              Logout
            </button>
          </div>
        </div>
      </div>
    </nav>
  )
}
