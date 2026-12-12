import { useState } from 'react'
import { apiRequest } from '../services/api'

const initialForm = {
  event_code: '',
  name: '',
  venue: '',
  category: '',
  event_datetime: '',
  ticket_price: '',
  seats_available: '',
}

export default function AdminPanel({ events, onEventChange }) {
  const [form, setForm] = useState(initialForm)
  const [editingEventId, setEditingEventId] = useState(null)
  const [message, setMessage] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [seatsToAdd, setSeatsToAdd] = useState('')

  function handleChange(e) {
    setForm({ ...form, [e.target.name]: e.target.value })
  }
  function handleEditSelect(e) {
  const eventId = Number(e.target.value)

  if (!eventId) {
    setEditingEventId(null)
    setForm(initialForm)
    return
  }

  const selected = events.find((event) => event.id === eventId)

  if (selected) {
    setEditingEventId(selected.id)
    setForm({
      event_code: selected.event_code,
      name: selected.name,
      venue: selected.venue,
      category: selected.category,
      event_datetime: selected.event_datetime.slice(0, 16),
      ticket_price: selected.ticket_price,
      seats_available: selected.seats_available,
    })
  }
}

  async function handleSubmit(e) {
    e.preventDefault()
    setMessage('')
    setError('')
    setLoading(true)

    try {
     await apiRequest(
  editingEventId
    ? `/api/events/${editingEventId}`
    : '/api/events',
  {
    method: editingEventId ? 'PUT' : 'POST',
    body: JSON.stringify({
      ...form,
      event_datetime: form.event_datetime,
      ticket_price: Number(form.ticket_price),
      seats_available: Number(form.seats_available),
    }),
  }
)

     setMessage(
  editingEventId
    ? 'Event updated successfully.'
    : 'Event created successfully.'
)
setForm(initialForm)
setEditingEventId(null)
      onEventChange()
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }
  async function handleDelete(eventId) {
  const confirmed = window.confirm(
    'Are you sure you want to delete this event?'
  )

  if (!confirmed) return

  setMessage('')
  setError('')

  try {
    await apiRequest(`/api/events/${eventId}`, {
      method: 'DELETE',
    })

    setMessage('Event deleted successfully.')

    if (editingEventId === eventId) {
      setEditingEventId(null)
      setForm(initialForm)
    }

    onEventChange()
  } catch (err) {
    setError(err.message)
  }
}
async function handleAddSeats(eventId) {
  const quantity = Number(seatsToAdd)

  if (!Number.isInteger(quantity) || quantity < 1) {
    setError('Enter a valid seat quantity (minimum 1).')
    return
  }

  setMessage('')
  setError('')

  try {
    await apiRequest(`/api/events/${eventId}/add-seats`, {
      method: 'POST',
      body: JSON.stringify({ seats_to_add: quantity }),
    })

    setMessage('Seats added successfully.')
    setSeatsToAdd('')
    onEventChange()
  } catch (err) {
    setError(err.message)
  }
}

  return (
    <section className="mx-auto max-w-7xl px-6 py-10">
      <h2 className="mb-6 text-2xl font-bold text-slate-900">
        Admin Dashboard
      </h2>

      <div className="max-w-2xl rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
       <h3 className="mb-5 text-lg font-semibold">
  {editingEventId ? 'Edit Event' : 'Create New Event'}
</h3>
        <div className="mb-5">
  <label className="mb-2 block text-sm font-medium text-slate-700">
    Select an event to edit
  </label>

  <select
    value={editingEventId || ''}
    onChange={handleEditSelect}
    className="w-full rounded-lg border border-slate-300 px-3 py-2"
  >
    <option value="">Create a new event</option>
    {events.map((event) => (
      <option key={event.id} value={event.id}>
        {event.name}
      </option>
    ))}
  </select>
  {editingEventId && (
  <>
    <button
      type="button"
      onClick={() => handleDelete(editingEventId)}
      className="mt-3 rounded-lg bg-red-600 px-4 py-2 text-sm font-semibold text-white hover:bg-red-700"
    >
      Delete Selected Event
    </button>

    <div className="mt-5 flex flex-wrap gap-3">
      <input
        type="number"
        min="1"
        value={seatsToAdd}
        onChange={(e) => setSeatsToAdd(e.target.value)}
        placeholder="Number of seats"
        className="w-48 rounded-lg border border-slate-300 px-3 py-2"
      />

      <button
        type="button"
        onClick={() => handleAddSeats(editingEventId)}
        className="rounded-lg bg-indigo-600 px-4 py-2 text-sm font-semibold text-white hover:bg-indigo-700"
      >
        Add Seats
      </button>
    </div>
  </>
)}
</div>

        <form onSubmit={handleSubmit} className="grid gap-4 sm:grid-cols-2">
          {[
            ['event_code', 'Event Code', 'text'],
            ['name', 'Event Name', 'text'],
            ['venue', 'Venue', 'text'],
            ['category', 'Category', 'text'],
            ['event_datetime', 'Event Date and Time', 'datetime-local'],
            ['ticket_price', 'Ticket Price (₹)', 'number'],
            ['seats_available', 'Available Seats', 'number'],
          ].map(([name, label, type]) => (
            <div key={name}>
              <label className="mb-1 block text-sm font-medium text-slate-700">
                {label}
              </label>
              <input
                name={name}
                type={type}
                value={form[name]}
                onChange={handleChange}
                required
                min={type === 'number' ? (name === 'ticket_price' ? '0' : '1') : undefined}
                step={name === 'ticket_price' ? '0.01' : undefined}
                className="w-full rounded-lg border border-slate-300 px-3 py-2"
              />
            </div>
          ))}

          {error && <p className="text-sm text-red-600 sm:col-span-2">{error}</p>}
          {message && <p className="text-sm text-green-600 sm:col-span-2">{message}</p>}

          <button
            type="submit"
            disabled={loading}
            className="rounded-lg bg-indigo-600 px-4 py-3 font-semibold text-white hover:bg-indigo-700 disabled:opacity-50 sm:col-span-2"
          >
            {loading
  ? editingEventId ? 'Updating...' : 'Creating...'
  : editingEventId ? 'Update Event' : 'Create Event'}
          </button>
        </form>
      </div>
    </section>
  )
}
