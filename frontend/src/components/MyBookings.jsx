import { useEffect, useState } from 'react'
import { apiRequest } from '../services/api'

export default function MyBookings() {
  const [bookings, setBookings] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  async function fetchBookings() {
    setLoading(true)
    setError('')

    try {
      const data = await apiRequest('/api/bookings/me')
      setBookings(data)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchBookings()
  }, [])

  async function handleCancel(bookingId) {
    try {
      await apiRequest(`/api/bookings/${bookingId}/cancel`, {
        method: 'POST',
      })
      fetchBookings()
    } catch (err) {
      setError(err.message)
    }
  }

  return (
    <section className="mx-auto max-w-7xl px-6 py-10">
      <h2 className="mb-6 text-2xl font-bold text-slate-900">
        My Bookings
      </h2>

      {loading && <p>Loading bookings...</p>}

      {error && <p className="text-red-600">{error}</p>}

      {!loading && bookings.length === 0 && !error && (
        <p className="text-slate-500">You have no bookings yet.</p>
      )}

      <div className="grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
        {bookings.map((booking) => (
          <article
            key={booking.id}
            className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm"
          >
            <h3 className="text-lg font-semibold">
             {booking.event_name || `Booking #${booking.id}`}
            </h3>
            <p className="mt-1 text-sm text-slate-500">
  {booking.venue}
</p>

            <p className="mt-2 text-sm text-slate-600">
              Tickets: {booking.ticket_count}
            </p>

            <p className="mt-1 text-sm text-slate-600">
              Total: ₹{Number(booking.total_price).toFixed(2)}
            </p>

            <p className="mt-1 text-sm text-slate-600">
              Status: {booking.status}
            </p>

            {booking.status === 'confirmed' && (
              <button
                onClick={() => handleCancel(booking.id)}
                className="mt-4 rounded-lg bg-red-600 px-4 py-2 text-sm font-semibold text-white hover:bg-red-700"
              >
                Cancel Booking
              </button>
            )}
          </article>
        ))}
      </div>
    </section>
  )
}