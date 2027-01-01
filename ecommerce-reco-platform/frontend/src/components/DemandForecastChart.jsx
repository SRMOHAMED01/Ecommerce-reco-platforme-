import React from "react"

const dayLabel = new Intl.DateTimeFormat(undefined, { month: "short", day: "numeric", timeZone: "UTC" })

export default function DemandForecastChart({ points }) {
  const max = Math.max(1, ...points.map(point => point.predicted_units))
  return (
    <section className="panel forecast-chart" aria-labelledby="daily-forecast">
      <h2 id="daily-forecast">Expected daily demand</h2>
      <ol className="bars">
        {points.map(point => (
          <li key={point.date}>
            <time dateTime={point.date}>{dayLabel.format(new Date(point.date))}</time>
            <meter min="0" max={max} value={point.predicted_units} aria-label="Expected demand" />
            <span>{point.predicted_units} units</span>
          </li>
        ))}
      </ol>
    </section>
  )
}
