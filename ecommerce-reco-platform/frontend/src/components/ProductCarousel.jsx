import React from "react"
import { Link } from "react-router-dom"

const currency = new Intl.NumberFormat(undefined, { style: "currency", currency: "BRL" })

export function productName(product) {
  const id = product.product_id
  if (!/^[a-z]+(-[a-z]+)+$/.test(id)) return product.category_name.replaceAll("_", " ") + " · " + id.slice(0, 8)
  return id.split("-").map(word => word[0].toUpperCase() + word.slice(1)).join(" ")
}

export function priceLabel(price) {
  return price == null ? "Price unavailable" : currency.format(Number(price))
}

export default function ProductCarousel({ products }) {
  if (!products.length) return <p className="notice">No products are available.</p>
  return (
    <ul className="product-grid">
      {products.map(product => (
        <li key={product.product_id} className="product">
          <span className="category">{product.category_name.replaceAll("_", " ")}</span>
          <h3><Link to={"/products/" + encodeURIComponent(product.product_id)}>{productName(product)}</Link></h3>
          <div className="product-meta">
            <strong>{priceLabel(product.typical_price)}</strong>
            <span>{product.reason || (product.units_sold + " units sold")}</span>
          </div>
        </li>
      ))}
    </ul>
  )
}
