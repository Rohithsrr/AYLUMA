import { useState } from 'react'
import { Link } from 'react-router-dom'
import api from '../api/client'

export default function SearchRidePage() {
  const [payload, setPayload] = useState({
    source_lat: 12.97, source_lng: 77.59, destination_lat: 12.92, destination_lng: 77.62,
    ride_time: new Date().toISOString(), radius_km: 5,
  })
  const [results, setResults] = useState([])

  const search = async () => {
    const { data } = await api.post('/rides/search', payload)
    setResults(data)
  }

  return (
    <div className="p-4 space-y-2">
      <h2 className="text-xl font-semibold">Search Ride</h2>
      <button className="bg-indigo-600 text-white px-4 py-2 rounded" onClick={search}>Find Matches</button>
      {results.map((r) => (
        <Link key={r.id} to={`/rides/${r.id}`} className="block p-3 bg-white border rounded">
          {r.source} → {r.destination} | ₹{r.price}
        </Link>
      ))}
    </div>
  )
}
