import React from 'react'
import { Link, Route, Routes, useLocation } from 'react-router-dom'
import { Dashboard } from './pages/Dashboard'
import { RunsList } from './pages/RunsList'
import { RunDetails } from './pages/RunDetails'
import { ThemeToggle } from './components/ThemeToggle'

const NavLink: React.FC<{ to: string; children: React.ReactNode }> = ({ to, children }) => {
  const loc = useLocation()
  const active = loc.pathname.startsWith(to)
  return (
    <Link className={`px-3 py-2 rounded ${active ? 'bg-blue-600 text-white' : 'hover:bg-blue-50'}`} to={to}>
      {children}
    </Link>
  )
}

export default function App() {
  return (
    <div className="min-h-screen">
      <header className="flex items-center justify-between p-4 border-b bg-white dark:bg-gray-800">
        <div className="font-semibold">TestOps AI</div>
        <nav className="flex gap-2">
          <NavLink to="/">Dashboard</NavLink>
          <NavLink to="/runs">Runs</NavLink>
        </nav>
        <ThemeToggle />
      </header>
      <main>
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/runs" element={<RunsList />} />
          <Route path="/runs/:id" element={<RunDetails />} />
        </Routes>
      </main>
    </div>
  )
}

