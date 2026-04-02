import { Navigate, Route, Routes, useLocation } from 'react-router-dom'
import LoginPage from './pages/LoginPage'
import HomePage from './pages/HomePage'
import OfferRidePage from './pages/OfferRidePage'
import SearchRidePage from './pages/SearchRidePage'
import RideDetailsPage from './pages/RideDetailsPage'
import ProfilePage from './pages/ProfilePage'
import NavBar from './components/NavBar'

function AuthGate({ children }) {
  const token = localStorage.getItem('token')
  const location = useLocation()
  if (!token && location.pathname !== '/login') return <Navigate to="/login" replace />
  return children
}

export default function App() {
  return (
    <AuthGate>
      <div className="max-w-2xl mx-auto min-h-screen bg-slate-50">
        <Routes>
          <Route path="/login" element={<LoginPage />} />
          <Route path="/" element={<HomePage />} />
          <Route path="/offer-ride" element={<OfferRidePage />} />
          <Route path="/search-ride" element={<SearchRidePage />} />
          <Route path="/rides/:id" element={<RideDetailsPage />} />
          <Route path="/profile" element={<ProfilePage />} />
        </Routes>
        <NavBar />
      </div>
    </AuthGate>
  )
}
