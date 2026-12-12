// import { useEffect, useState } from 'react'
// import Auth from './components/Auth'
// import './App.css'
import { useEffect, useState } from 'react'
import Auth from './components/Auth'
import Booking from './components/Booking'
import './App.css'
import AdminPanel from './components/AdminPanel'
import MyBookings from './components/MyBookings'
import { apiRequest } from './services/api'

const API_URL = 'http://localhost:8000'

function App() {
  const [token, setToken] = useState(() => localStorage.getItem('access_token'))
  const [userRole, setUserRole] = useState(() => localStorage.getItem('user_role'))
  const [events, setEvents] = useState([])
  const [selectedEvent, setSelectedEvent] = useState(null)
  const [showMyBookings, setShowMyBookings] = useState(false)
  const [search, setSearch] = useState('')
const [filters, setFilters] = useState({
  venue: '',
  category: '',
  start_date: '',
  end_date: '',
  min_price: '',
  max_price: '',
})
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  async function fetchEvents(searchTerm = '', activeFilters = filters) {
  setLoading(true)
  setError('')

  try {
    const params = new URLSearchParams()

    if (searchTerm.trim()) params.append('name', searchTerm.trim())

    Object.entries(activeFilters).forEach(([key, value]) => {
      if (value) {
        params.append(key, value)
      }
    })

    const endpoint = params.toString()
      ? `${API_URL}/api/events/search?${params.toString()}`
      : `${API_URL}/api/events`

    const response = await fetch(endpoint)

    if (!response.ok) {
      throw new Error('Unable to load events.')
    }

    setEvents(await response.json())
  } catch {
    setError('Could not connect to the server. Please try again.')
  } finally {
    setLoading(false)
  }
}
  useEffect(() => {
    if (token) {
      fetchEvents()
    }
  }, [token])

  function handleSearch(event) {
    event.preventDefault()
    fetchEvents(search)
  }
  function handleFilterChange(event) {
  const { name, value } = event.target

  setFilters((previous) => ({
    ...previous,
    [name]: value,
  }))
}

function handleApplyFilters(event) {
  event.preventDefault()
  fetchEvents(search, filters)
}

  function handleLogout() {
    localStorage.removeItem('user_role')
    localStorage.removeItem('access_token')
    setToken(null)
    setEvents([])
  }

  function formatDate(date) {
    return new Date(date).toLocaleString('en-IN', {
      dateStyle: 'medium',
      timeStyle: 'short',
    })
  }

  if (!token) {
    return (
  <Auth
    onLogin={() => {
      setToken(localStorage.getItem('access_token'))
      setUserRole(localStorage.getItem('user_role'))
    }}
  />
)
  }

  return (
    <div className="min-h-screen bg-slate-50 text-slate-800">
      <header className="border-b border-slate-200 bg-white">
        <nav className="mx-auto flex max-w-7xl items-center justify-between px-6 py-5">
          <a href="/" className="text-2xl font-bold tracking-tight text-indigo-700">
            Event Ticket Booking System<span className="text-orange-500">.</span>
          </a>

          <div className="flex items-center gap-5">
            <span className="hidden text-sm font-medium text-slate-500 sm:inline">
              Discover. Book. Experience.
            </span>
            <button
  onClick={() => setShowMyBookings(!showMyBookings)}
  className="rounded-lg border border-indigo-600 px-4 py-2 text-sm font-semibold text-indigo-600 hover:bg-indigo-50"
>
  {showMyBookings ? 'Explore Events' : 'My Bookings'}
</button>
            <button
              onClick={handleLogout}
              className="rounded-lg bg-indigo-600 px-4 py-2 text-sm font-semibold text-white hover:bg-indigo-700"
            >
              Logout
            </button>
          </div>
        </nav>
      </header>
{userRole === 'admin' && (
  <AdminPanel
  events={events}
  onEventChange={() => fetchEvents(search)}
/>
)}
            <main>
        {showMyBookings ? (
          <MyBookings />
        ) : (
          <>
            <section className="bg-indigo-700 px-6 py-16 text-white md:py-24">
          <div className="mx-auto max-w-7xl">
            <p className="mb-4 text-sm font-semibold uppercase tracking-widest text-indigo-200">
              Your next experience starts here
            </p>

            <h1 className="max-w-3xl text-4xl font-bold leading-tight md:text-6xl">
              Find events worth remembering.
            </h1>

            <p className="mt-5 max-w-xl text-base text-indigo-100 md:text-lg">
              Explore events, discover new experiences, and book your tickets
              in just a few clicks.
            </p>

            {/* <form
              onSubmit={handleSearch}
              className="mt-9 flex max-w-2xl flex-col gap-3 rounded-xl bg-white p-3 shadow-lg sm:flex-row"
            >
              <input
                type="search"
                value={search}
                onChange={(event) => setSearch(event.target.value)}
                placeholder="Search by event name..."
                aria-label="Search events"
                className="min-w-0 flex-1 rounded-lg px-4 py-3 text-slate-800 outline-none focus:ring-2 focus:ring-indigo-400"
              />

              <button
                type="submit"
                className="rounded-lg bg-orange-500 px-7 py-3 font-semibold text-white hover:bg-orange-600"
              >
                Search events
              </button>
            </form> */}
            <form
  onSubmit={handleApplyFilters}
 className="mt-8 rounded-xl bg-white p-5 shadow-lg"
>
  <div className="grid grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-4">
  <input
  type="search"

  value={search}
  onChange={(event) => setSearch(event.target.value)}
  placeholder="Event Name"
  aria-label="Event name"
  className="rounded-lg border border-slate-300 px-3 py-2 text-slate-800"
/>
  <input
    name="venue"
    value={filters.venue}
    onChange={handleFilterChange}
    placeholder="Filter by venue"
    className="rounded-lg border border-slate-300 px-3 py-2 text-slate-800"
  />

  <input
    name="category"
    value={filters.category}
    onChange={handleFilterChange}
    placeholder="Filter by category"
    className="rounded-lg border border-slate-300 px-3 py-2 text-slate-800"
  />

  <div className="flex flex-col gap-1">
  <label className="text-sm font-medium text-slate-700">
    Start Date
  </label>
  <input
    type="date"
    name="start_date"
    value={filters.start_date}
    onChange={handleFilterChange}
    className="rounded-lg border border-slate-300 px-3 py-2 text-slate-800"
  />
</div>

<div className="flex flex-col gap-1">
  <label className="text-sm font-medium text-slate-700">
    End Date
  </label>
  <input
    type="date"
    name="end_date"
    value={filters.end_date}
    onChange={handleFilterChange}
    className="rounded-lg border border-slate-300 px-3 py-2 text-slate-800"
  />
</div>

  <input
    type="number"
    name="min_price"
    min="0"
    value={filters.min_price}
    onChange={handleFilterChange}
    placeholder="Minimum price"
    className="rounded-lg border border-slate-300 px-3 py-2 text-slate-800"
  />

  <input
    type="number"
    name="max_price"
    min="0"
    value={filters.max_price}
    onChange={handleFilterChange}
    placeholder="Maximum price"
    className="rounded-lg border border-slate-300 px-3 py-2 text-slate-800"
  />
  </div>

  <div className="mt-4 flex gap-3">
  <button
    type="submit"
    className="rounded-lg bg-indigo-600 px-6 py-3 font-semibold text-white hover:bg-indigo-700"
  >
    Search
  </button>

  <button
    type="button"
    onClick={() => {
      setSearch('')
      const emptyFilters = {
        venue: '',
        category: '',
        start_date: '',
        end_date: '',
        min_price: '',
        max_price: '',
      }
      setFilters(emptyFilters)
      fetchEvents('', emptyFilters)
    }}
    className="rounded-lg bg-slate-100 px-6 py-3 font-semibold text-slate-700 hover:bg-slate-200"
  >
    Clear Filters
  </button>
</div>
</form>
          </div>
        </section>

        <section className="mx-auto max-w-7xl px-6 py-14">
          <div className="mb-8 flex flex-wrap items-end justify-between gap-4">
            <div>
              <p className="text-sm font-semibold uppercase tracking-wider text-indigo-600">
                Explore
              </p>
              <h2 className="mt-2 text-3xl font-bold text-slate-900">
                Upcoming events
              </h2>
              <p className="mt-2 text-slate-500">
                Find your next unforgettable experience.
              </p>
            </div>

            <button
             onClick={() => {
  setSearch('')
  const emptyFilters = {
    venue: '',
    category: '',
    start_date: '',
    end_date: '',
    min_price: '',
    max_price: '',
  }
  setFilters(emptyFilters)
  fetchEvents('', emptyFilters)
}}
              className="rounded-lg border border-slate-300 px-4 py-2 text-sm font-medium hover:bg-slate-100"
            >
              Clear search
            </button>
          </div>

          {loading && (
            <p className="py-12 text-center text-slate-500">
              Loading events...
            </p>
          )}

          {error && (
            <div className="rounded-xl border border-red-200 bg-red-50 p-5 text-center text-red-700">
              {error}
            </div>
          )}

          {!loading && !error && events.length === 0 && (
            <div className="rounded-xl border border-slate-200 bg-white p-12 text-center">
              <h3 className="text-lg font-semibold">No events found</h3>
              <p className="mt-2 text-slate-500">
                Try another search or check back later.
              </p>
            </div>
          )}

          {!loading && !error && events.length > 0 && (
            <div className="grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
              {events.map((event) => (
                <article
                  key={event.id}
                  className="overflow-hidden rounded-2xl border border-slate-200 bg-white shadow-sm transition hover:-translate-y-1 hover:shadow-lg"
                >
                  <div className="flex h-36 items-center justify-center bg-gradient-to-br from-indigo-600 to-violet-500">
                    <span className="text-5xl font-bold text-white/90">
                      {event.category?.charAt(0)?.toUpperCase() || 'E'}
                    </span>
                  </div>

                  <div className="p-6">
                    <span className="rounded-full bg-indigo-50 px-3 py-1 text-xs font-semibold text-indigo-700">
                      {event.category}
                    </span>

                    <h3 className="mt-4 text-xl font-bold text-slate-900">
                      {event.name}
                    </h3>

                    <p className="mt-2 text-sm text-slate-500">
                      {event.venue}
                    </p>

                    <p className="mt-3 text-sm text-slate-600">
                      {formatDate(event.event_datetime)}
                    </p>

                    <div className="mt-5 flex items-center justify-between border-t border-slate-100 pt-4">
                      <div>
                        <p className="text-xs text-slate-500">Ticket price</p>
                        <p className="text-xl font-bold text-indigo-700">
                          {String.fromCharCode(0x20B9)}
                          {Number(event.ticket_price).toFixed(2)}
                        </p>
                      </div>

                      <p className="text-right text-xs text-slate-500">
                        <span className="block text-lg font-semibold text-slate-800">
                          {event.seats_available}
                        </span>
                        seats left
                      </p>
                                      </div>

                    <button
                      onClick={() => setSelectedEvent(event)}
                      disabled={
                        event.seats_available === 0 ||
                        new Date(event.event_datetime) <= new Date()
                      }
                      className="mt-5 w-full rounded-lg bg-indigo-600 px-4 py-3 font-semibold text-white hover:bg-indigo-700 disabled:cursor-not-allowed disabled:bg-slate-300"
                    >
                      {event.seats_available === 0
                        ? 'Sold Out'
                        : new Date(event.event_datetime) <= new Date()
                          ? 'Event Ended'
                          : 'Book Tickets'}
                    </button>
                  </div>
                </article>
              ))}
            </div>
          )}
               </section>
          </>
        )}
      </main>
           {selectedEvent && (
        <Booking
          event={selectedEvent}
          onClose={() => setSelectedEvent(null)}
          onBooked={() => fetchEvents(search)}
        />
      )}
      <footer className="border-t border-slate-200 bg-white px-6 py-6 text-center text-sm text-slate-500">
        {String.fromCharCode(0x00A9)} {new Date().getFullYear()} Event Ticket Booking System. All rights reserved.
      </footer>
    </div>
  )
}

export default App
