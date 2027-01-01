import React, { useState } from "react"
import { useSearchParams } from "react-router-dom"
import { useApi } from "../api/client"
import { productName } from "../components/ProductCarousel"
import DemandForecastChart from "../components/DemandForecastChart"

export default function AdminDashboard() {
  const [params, setParams] = useSearchParams()
  const [stock, setStock] = useState("")
  const [horizon, setHorizon] = useState(14)
  const products = useApi("/products?limit=100")
  const summary = useApi("/admin/summary")
  const productId = params.get("product") || products.data?.[0]?.product_id
  const forecast = useApi(productId ? "/forecast/" + encodeURIComponent(productId) + "?horizon_days=" + horizon : null)
  const projection = forecast.data
  const available = stock === "" ? null : Number(stock)
  const gap = projection && Number.isInteger(available) && available >= 0
    ? Math.max(0, Math.ceil(projection.projected_units - available))
    : null

  return (
    <>
      <section className="hero planning-hero">
        <div>
          <h1>Stock planner</h1>
          <p>Compare expected demand with units on hand. Forecast dates start after the final day in the dataset.</p>
        </div>
        {summary.data?.data_through && (
          <p className="dataset">{summary.data.dataset === "demo" ? "Sample data" : "Olist data"} through <time>{summary.data.data_through}</time></p>
        )}
      </section>
      {products.error && <p className="notice" role="alert">{products.error}</p>}
      {products.loading && <p role="status">Loading products…</p>}
      {productId && (
        <section className="panel planner-inputs" aria-label="Forecast inputs">
          <label>Product
            <select value={productId} onChange={event => { setParams({ product: event.target.value }); setStock("") }}>
              {productId && !products.data?.some(product => product.product_id === productId) && (
                <option value={productId}>{projection ? productName(projection.product) : productId}</option>
              )}
              {products.data?.map(product => <option key={product.product_id} value={product.product_id}>{productName(product)}</option>)}
            </select>
          </label>
          <label>Forecast window
            <select value={horizon} onChange={event => setHorizon(Number(event.target.value))}>
              <option value="7">7 days</option><option value="14">14 days</option><option value="28">28 days</option>
            </select>
          </label>
          <label>Units on hand
            <input type="number" min="0" step="1" value={stock} placeholder="Enter stock count" onChange={event => setStock(event.target.value)} />
          </label>
        </section>
      )}
      {forecast.loading && <p role="status">Calculating forecast…</p>}
      {forecast.error && <p className="notice" role="alert">{forecast.error}</p>}
      {projection && (
        <>
          <dl className="metrics">
            <div className="panel"><dt>Expected demand</dt><dd>{projection.projected_units} units</dd></div>
            <div className="panel"><dt>Projected stock gap</dt><dd>{gap === null ? "Enter stock count" : gap + " units"}</dd></div>
            <div className="panel">
              <dt>Average daily forecast error</dt><dd>{projection.mae} units</dd>
              <p>Flat average: {projection.reference_mae} units over the same {projection.holdout_days}-day holdout. Lower is better.</p>
            </div>
          </dl>
          <DemandForecastChart points={projection.points} />
        </>
      )}
    </>
  )
}
