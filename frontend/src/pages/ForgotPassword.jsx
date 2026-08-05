import React, { useState } from 'react'
import { requestPasswordReset } from '../services/authService'
import useForm from '../hooks/useForm'

export default function ForgotPassword(){
  const { values, handleChange } = useForm({ email: '' })
  const [message, setMessage] = useState('')
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  const handleSubmit = async (e) => {
    e.preventDefault()
    setLoading(true)
    setError('')
    setMessage('')
    try {
      const response = await requestPasswordReset(values)
      setMessage(response.data.message)
    } catch (err) {
      setError(err.response?.data?.error || 'Request failed')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="p-8 max-w-md mx-auto">
      <h2 className="text-2xl font-semibold">Forgot Password</h2>
      <form onSubmit={handleSubmit} className="mt-4 space-y-4">
        <input
          name="email"
          value={values.email}
          onChange={handleChange}
          className="w-full p-2 border rounded"
          placeholder="Email"
          type="email"
          required
        />
        {error && <p className="text-red-600">{error}</p>}
        {message && <p className="text-green-600">{message}</p>}
        <button type="submit" className="w-full p-2 bg-blue-600 text-white rounded" disabled={loading}>
          {loading ? 'Sending...' : 'Send reset link'}
        </button>
      </form>
    </div>
  )
}
