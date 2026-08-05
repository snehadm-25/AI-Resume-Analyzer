import { useState } from 'react'

export default function useForm(initial = {}){
  const [values, setValues] = useState(initial)
  const [errors, setErrors] = useState({})

  const handleChange = (e) => {
    const { name, value } = e.target
    setValues(prev => ({ ...prev, [name]: value }))
  }

  const reset = () => {
    setValues(initial)
    setErrors({})
  }

  return { values, errors, setErrors, handleChange, reset }
}
