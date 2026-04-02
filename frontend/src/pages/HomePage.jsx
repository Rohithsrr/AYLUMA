import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import api from '../api/client'

export default function HomePage() {
  const [rides, setRides] = useState([])

  useEffect(() => {
    api.get('/rides/mine').then((res) => setRides(res.data)).catch(() => {})
  }, [])

  return (
    <div className="p-4 space-y-4">
      <h2 className="text-xl font-semibold">Available & Recent Rides</h2>
      <div className="h-52 rounded-xl border bg-slate-100 flex items-center justify-center text-slate-500">
        Google Maps Preview (attach API key in production)
      </div>
      {rides.map((ride) => (
        <Link key={ride.id} to={`/rides/${ride.id}`} className="block bg-white p-3 rounded-lg border">
          <p className="font-medium">{ride.source} → {ride.destination}</p>
          <p className="text-sm text-slate-600">₹{ride.price} • {new Date(ride.ride_time).toLocaleString()}</p>
        </Link>
      ))}
    </div>
  )
}
