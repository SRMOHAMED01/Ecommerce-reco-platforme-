import React from "react"
import { Link, useParams } from "react-router-dom"
import { useApi } from "../api/client"
import { priceLabel, productName } from "../components/ProductCarousel"

export default function ProductDetail() {
  const { productId } = useParams()
  const product = useApi("/products/" + encodeURIComponent(productId))

  return (
    <>
      <p><Link to="/">← Back to catalog</Link></p>
      {product.loading && <p role="status">Loading product…</p>}
      {product.error && <p className="notice" role="alert">{product.error}</p>}
      {product.data && (
        <section className="panel detail">
          <p className="category">{product.data.category_name.replaceAll("_", " ")}</p>
          <h1>{productName(product.data)}</h1>
          <p>{priceLabel(product.data.typical_price)} historical median price</p>
          <p>{product.data.units_sold} units sold in the dataset</p>
          <Link className="button" to={"/planning?product=" + encodeURIComponent(productId)}>Plan stock for this product</Link>
        </section>
      )}
    </>
  )
}
