import React, { useState } from "react"
import { Link } from "react-router-dom"
import { useApi } from "../api/client"
import ProductCarousel from "../components/ProductCarousel"

export default function Home() {
  const [profile, setProfile] = useState("")
  const [submittedProfile, applyProfile] = useState("")
  const [offset, setOffset] = useState(0)
  const summary = useApi("/admin/summary")
  const recommendations = useApi("/recommendations?n=3&user_id=" + encodeURIComponent(submittedProfile))
  const catalog = useApi("/products?limit=12&offset=" + offset)

  return (
    <>
      <section className="hero">
        <div>
          <h1>Discover products.<br />Plan what to stock.</h1>
          <p>Explore recommendations from purchase history, then see what demand could mean for your inventory.</p>
        </div>
        <Link to="/planning" className="button">Open stock planner</Link>
      </section>
      <section aria-labelledby="discovery">
        <div className="section-heading">
          <div>
            <h2 id="discovery">{recommendations.data?.is_cold_start ? "Popular products" : "Recommended products"}</h2>
            {summary.data?.dataset === "demo" && <p>Sample profiles: demo-1, demo-2, demo-3.</p>}
          </div>
          <form onSubmit={event => { event.preventDefault(); applyProfile(profile.trim()) }} className="profile-form">
            <label htmlFor="profile">Shopper profile</label>
            <div className="input-row">
              <input id="profile" value={profile} maxLength={128} onChange={event => setProfile(event.target.value)} placeholder="Enter profile ID" />
              <button type="submit">Apply</button>
            </div>
          </form>
        </div>
        {recommendations.loading && <p role="status">Loading recommendations…</p>}
        {recommendations.error && <p className="notice" role="alert">{recommendations.error}</p>}
        {recommendations.data && <ProductCarousel products={recommendations.data.products} />}
      </section>
      <section aria-labelledby="catalog">
        <div className="section-heading"><h2 id="catalog">Catalog</h2></div>
        {catalog.loading && <p role="status">Loading catalog…</p>}
        {catalog.error && <p className="notice" role="alert">{catalog.error}</p>}
        {catalog.data && <ProductCarousel products={catalog.data} />}
        {(offset > 0 || (summary.data?.products ?? 0) > 12) && (
          <div className="input-row pagination">
            <button disabled={offset === 0 || catalog.loading} onClick={() => setOffset(offset - 12)}>Previous</button>
            <button disabled={!catalog.data || catalog.data.length < 12 || offset + 12 >= (summary.data?.products ?? Infinity)} onClick={() => setOffset(offset + 12)}>Next</button>
          </div>
        )}
      </section>
    </>
  )
}
