import React from "react"
import { Link, NavLink } from "react-router-dom"

export default function Navbar() {
  return (
    <header className="topbar">
      <div className="shell nav">
        <Link to="/" className="brand">Shelf<span>Signal</span></Link>
        <nav aria-label="Main navigation">
          <NavLink to="/" end>Catalog</NavLink>
          <NavLink to="/planning">Stock planner</NavLink>
        </nav>
      </div>
    </header>
  )
}
