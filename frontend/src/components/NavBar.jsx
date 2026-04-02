import { Link } from 'react-router-dom'

export default function NavBar() {
  return (
    <nav className="sticky bottom-0 bg-white border-t p-3 flex justify-around text-sm md:justify-center md:gap-8">
      <Link to="/">Home</Link>
      <Link to="/offer-ride">Offer</Link>
      <Link to="/search-ride">Search</Link>
      <Link to="/profile">Profile</Link>
    </nav>
  )
}
