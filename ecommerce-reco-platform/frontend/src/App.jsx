/*
=====================================================================
FICHIER : App.jsx -- routes de la boutique
=====================================================================
/               -> Home.jsx (recommandations + tendances)
/product/:id     -> ProductDetail.jsx
/cart            -> Cart.jsx
/admin           -> AdminDashboard.jsx

import { Routes, Route } from "react-router-dom"
import Navbar from "./components/Navbar"
import Home from "./pages/Home"
import ProductDetail from "./pages/ProductDetail"
import Cart from "./pages/Cart"
import AdminDashboard from "./pages/AdminDashboard"

function App() {
  return (<>
    <Navbar />
    <Routes>
      <Route path="/" element={<Home />} />
      <Route path="/product/:productId" element={<ProductDetail />} />
      <Route path="/cart" element={<Cart />} />
      <Route path="/admin" element={<AdminDashboard />} />
    </Routes>
  </>)
}
export default App
*/

// Ecris ton code ici.
