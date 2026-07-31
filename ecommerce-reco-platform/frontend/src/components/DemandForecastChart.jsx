/*
=====================================================================
FICHIER : DemandForecastChart.jsx
=====================================================================
RELATION : appelle GET /api/forecast/{productId} (forecast.py).

Props : { data: Array<{date, predicted_value, lower_bound, upper_bound}> }

Avec Recharts <ComposedChart> :
- <Line> pour predicted_value
- <Area> semi-transparente entre lower_bound et upper_bound (intervalle
  de confiance Prophet -- info precieuse a visualiser)
*/

// Ecris ton code ici.
