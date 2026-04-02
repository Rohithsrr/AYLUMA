import { createContext, useContext, useState } from 'react'
import api from '../api/client'

const AuthContext = createContext(null)

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null)

  const loginWithFirebaseToken = async (idToken, name) => {
    const { data } = await api.post('/auth/firebase-login', { id_token: idToken, name })
    localStorage.setItem('token', data.access_token)
    const me = await api.get('/users/me')
    setUser(me.data)
  }

  const logout = () => {
    localStorage.removeItem('token')
    setUser(null)
  }

  return (
    <AuthContext.Provider value={{ user, setUser, loginWithFirebaseToken, logout }}>
      {children}
    </AuthContext.Provider>
  )
}

export const useAuth = () => useContext(AuthContext)
