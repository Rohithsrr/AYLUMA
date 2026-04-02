import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { requestOtp, setupRecaptcha } from '../utils/firebase'
import { useAuth } from '../contexts/AuthContext'

export default function LoginPage() {
  const [phone, setPhone] = useState('')
  const [name, setName] = useState('')
  const [code, setCode] = useState('')
  const [confirmation, setConfirmation] = useState(null)
  const { loginWithFirebaseToken } = useAuth()
  const navigate = useNavigate()

  const sendOtp = async () => {
    const verifier = setupRecaptcha()
    const result = await requestOtp(phone, verifier)
    setConfirmation(result)
  }

  const verifyOtp = async () => {
    const cred = await confirmation.confirm(code)
    const idToken = await cred.user.getIdToken()
    await loginWithFirebaseToken(idToken, name)
    navigate('/')
  }

  return (
    <div className="max-w-md mx-auto p-4 space-y-3">
      <h1 className="text-2xl font-bold">AY LUMA Login</h1>
      <input className="w-full border p-2 rounded" placeholder="Name" value={name} onChange={(e) => setName(e.target.value)} />
      <input className="w-full border p-2 rounded" placeholder="+911234567890" value={phone} onChange={(e) => setPhone(e.target.value)} />
      <button className="w-full bg-blue-600 text-white p-2 rounded" onClick={sendOtp}>Send OTP</button>
      <input className="w-full border p-2 rounded" placeholder="OTP" value={code} onChange={(e) => setCode(e.target.value)} />
      <button className="w-full bg-green-600 text-white p-2 rounded" onClick={verifyOtp} disabled={!confirmation}>Verify & Login</button>
      <div id="recaptcha-container"></div>
    </div>
  )
}
