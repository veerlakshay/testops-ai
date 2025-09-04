import React from 'react'

export const ThemeToggle: React.FC = () => {
  const [dark, setDark] = React.useState(() => localStorage.getItem('theme') === 'dark')
  React.useEffect(() => {
    document.documentElement.classList.toggle('dark', dark)
    localStorage.setItem('theme', dark ? 'dark' : 'light')
  }, [dark])
  return (
    <button className="text-sm px-3 py-1 border rounded" onClick={() => setDark(d => !d)}>
      {dark ? 'Light' : 'Dark'} Mode
    </button>
  )
}

