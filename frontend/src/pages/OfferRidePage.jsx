import { useState } from 'react'
import api from '../api/client'

const initial = {
  source: '', destination: '', source_lat: 12.97, source_lng: 77.59,
  destination_lat: 12.92, destination_lng: 77.62, ride_time: '', seats_total: 1, price: 100,
}

export default function OfferRidePage() {
  const [form, setForm] = useState(initial)

  const submit = async () => {
    await api.post('/rides', form)
    alert('Ride created')
  }

  return (
    <div className="p-4 space-y-2">
      <h2 className="text-xl font-semibold">Offer Ride</h2>
      {Object.keys(initial).map((k) => (
        <input key={k} className="w-full border rounded p-2" placeholder={k} value={form[k]}
          onChange={(e) => setForm((p) => ({ ...p, [k]: ['seats_total','price','source_lat','source_lng','destination_lat','destination_lng'].includes(k) ? Number(e.target.value) : e.target.value }))} />
      ))}
      <button className="bg-blue-600 text-white px-4 py-2 rounded" onClick={submit}>Create</button>
    </div>
  )
}
