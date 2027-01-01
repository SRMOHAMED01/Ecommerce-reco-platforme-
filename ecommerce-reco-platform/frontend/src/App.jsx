import React from "react"
import { Link, Route, Routes } from "react-router-dom"
import Navbar from "./components/Navbar"
import Home from "./pages/Home"
import ProductDetail from "./pages/ProductDetail"
import AdminDashboard from "./pages/AdminDashboard"

export default function App() {
  return (
    <>
      <Navbar />
      <main className="shell">
        <Routes>
          <Route index element={<Home />} />
          <Route path="/products/:productId" element={<ProductDetail />} />
          <Route path="/planning" element={<AdminDashboard />} />
          <Route path="*" element={<section className="panel"><h1>Page unavailable</h1><Link to="/">Open catalog</Link></section>} />
        </Routes>
      </main>
    </>
  )
}
