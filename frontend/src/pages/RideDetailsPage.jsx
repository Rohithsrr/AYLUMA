import { useEffect, useState } from 'react'
import { useParams } from 'react-router-dom'
import api from '../api/client'

export default function RideDetailsPage() {
  const { id } = useParams()
  const [ride, setRide] = useState(null)

  useEffect(() => {
    api.get(`/rides/${id}`).then((res) => setRide(res.data))
  }, [id])

  const requestJoin = async () => {
    await api.post('/ride-requests', { ride_id: Number(id) })
    alert('Join request sent')
  }

  if (!ride) return <div className="p-4">Loading...</div>

  return (
    <div className="p-4 space-y-2">
      <h2 className="text-xl font-semibold">Ride Details</h2>
      <p>{ride.source} → {ride.destination}</p>
      <p>Time: {new Date(ride.ride_time).toLocaleString()}</p>
      <p>Seats: {ride.seats_available}</p>
      <p>Price: ₹{ride.price}</p>
      <button className="bg-green-600 text-white px-4 py-2 rounded" onClick={requestJoin}>Request to Join</button>
    </div>
  )
}
