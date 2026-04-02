import { useEffect, useState } from 'react'
import api from '../api/client'

export default function ProfilePage() {
  const [me, setMe] = useState(null)

  useEffect(() => {
    api.get('/users/me').then((res) => setMe(res.data))
  }, [])

  if (!me) return <div className="p-4">Loading profile...</div>

  return (
    <div className="p-4 space-y-2">
      <h2 className="text-xl font-semibold">My Profile</h2>
      <p>Name: {me.name}</p>
      <p>Phone: {me.phone}</p>
      <p>Rating: {me.rating.toFixed(1)}</p>
      <p>Rides Count: {me.rides_count}</p>
    </div>
  )
}
