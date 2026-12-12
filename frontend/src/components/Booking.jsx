import { useState } from 'react'
import { apiRequest } from '../services/api'

export default function Booking({ event, onClose, onBooked }) {
  const [ticketCount, setTicketCount] = useState(1)
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)
  const [success, setSuccess] = useState('')

  async function handleBooking(e) {
    e.preventDefault()
    setError('')
    setSuccess('')
    setLoading(true)

    try {
      const result = await apiRequest(`/api/events/${event.id}/book`, {
        method: 'POST',
        body: JSON.stringify({ ticket_count: Number(ticketCount) }),
      })

      setSuccess(result.message || 'Tickets booked successfully.')
      onBooked()
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/50 px-4">
      <div className="w-full max-w-md rounded-2xl bg-white p-6 shadow-xl">
        <div className="flex items-center justify-between">
          <h2 className="text-xl font-bold text-slate-900">Book Tickets</h2>
          <button onClick={onClose} className="text-2xl text-slate-500">
            &times;
          </button>
        </div>

        <h3 className="mt-5 text-lg font-semibold">{event.name}</h3>
        <p className="mt-1 text-sm text-slate-500">{event.venue}</p>

        <p className="mt-4 text-sm text-slate-600">
          Price per ticket: ₹{Number(event.ticket_price).toFixed(2)}
        </p>
        <p className="mt-1 text-sm text-slate-600">
          Available seats: {event.seats_available}
        </p>

        <form onSubmit={handleBooking} className="mt-5 space-y-4">
          <div>
            <label className="mb-2 block text-sm font-medium text-slate-700">
              Number of tickets
            </label>
            <input
              type="number"
              min="1"
              max={event.seats_available}
              value={ticketCount}
              onChange={(e) => setTicketCount(e.target.value)}
              required
              className="w-full rounded-lg border border-slate-300 px-4 py-3"
            />
          </div>

          <p className="font-semibold text-indigo-700">
            Total: ₹
            {(Number(event.ticket_price) * Number(ticketCount || 0)).toFixed(2)}
          </p>

          {error && <p className="text-sm text-red-600">{error}</p>}
          {success && <p className="text-sm text-green-600">{success}</p>}

          <button
            type="submit"
            disabled={
              loading ||
              !Number.isInteger(Number(ticketCount)) ||
              Number(ticketCount) < 1 ||
              Number(ticketCount) > event.seats_available
            }
            className="w-full rounded-lg bg-indigo-600 py-3 font-semibold text-white hover:bg-indigo-700 disabled:opacity-50"
          >
            {loading ? 'Booking...' : 'Confirm Booking'}
          </button>
        </form>
      </div>
    </div>
  )
}