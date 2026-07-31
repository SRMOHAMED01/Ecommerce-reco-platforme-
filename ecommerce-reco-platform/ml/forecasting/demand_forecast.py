"""
=====================================================================
FICHIER : ml/forecasting/demand_forecast.py
ROLE    : Fonctions reutilisables de prevision (Prophet + XGBoost)
=====================================================================

RELATION : importe par train.py et par backend/app/routers/forecast.py
(qui charge les .pkl produits par train.py).

CE QUE TU DOIS ECRIRE
------------------------
1. train_prophet_model(df: pd.DataFrame) :
   -- df doit avoir exactement [ds, y]
   from prophet import Prophet
   model = Prophet(weekly_seasonality=True, yearly_seasonality=False)
   model.fit(df)
   return model

2. forecast_prophet(model, horizon_days: int = 30) -> pd.DataFrame :
   future = model.make_future_dataframe(periods=horizon_days)
   forecast = model.predict(future)
   return forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].tail(horizon_days)

3. build_lag_features(df) -> pd.DataFrame (alternative XGBoost) :
   df = df.sort_values('sale_date').copy()
   df['lag_7'] = df['daily_units_sold'].shift(7)
   df['lag_14'] = df['daily_units_sold'].shift(14)
   df['rolling_mean_7'] = df['daily_units_sold'].rolling(7).mean()
   df['day_of_week'] = df['sale_date'].dt.dayofweek
   df['is_weekend'] = df['day_of_week'].isin([5,6]).astype(int)
   return df.dropna()

4. train_xgboost_model(df_with_features) :
   from xgboost import XGBRegressor
   feature_cols = ['lag_7', 'lag_14', 'rolling_mean_7', 'day_of_week', 'is_weekend']
   model = XGBRegressor(n_estimators=100, max_depth=4, learning_rate=0.1)
   model.fit(df_with_features[feature_cols], df_with_features['daily_units_sold'])
   return model

5. evaluate_forecast(y_true, y_pred) -> dict :
   from sklearn.metrics import mean_absolute_error, mean_squared_error
   return {"mae": mean_absolute_error(y_true, y_pred), "rmse": mean_squared_error(y_true, y_pred, squared=False)}
"""

# Ecris ton code ici.
