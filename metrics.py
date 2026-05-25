"""
Evaluation Metrics for Linear Regression
Both from-scratch and sklearn implementations
"""

import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Sample data: actual vs predicted values
y_actual    = np.array([40, 55, 60, 75, 85])
y_predicted = np.array([41, 52, 63, 74, 86])   # From our model

# ============================================================
# FROM SCRATCH
# ============================================================
n = len(y_actual)
residuals = y_actual - y_predicted

# MAE: Mean of absolute errors
mae_scratch = np.sum(np.abs(residuals)) / n

# MSE: Mean of squared errors
mse_scratch = np.sum(residuals ** 2) / n

# RMSE: Square root of MSE
rmse_scratch = np.sqrt(mse_scratch)

# R²: 1 - (SSR / SST)
ssr = np.sum(residuals ** 2)
sst = np.sum((y_actual - np.mean(y_actual)) ** 2)
r2_scratch = 1 - (ssr / sst)

print("--- FROM SCRATCH ---")
print(f"MAE:  {mae_scratch:.4f}")
print(f"MSE:  {mse_scratch:.4f}")
print(f"RMSE: {rmse_scratch:.4f}")
print(f"R²:   {r2_scratch:.4f}")

# ============================================================
# USING SKLEARN
# ============================================================
print("\n--- SCIKIT-LEARN ---")
print(f"MAE:  {mean_absolute_error(y_actual, y_predicted):.4f}")
print(f"MSE:  {mean_squared_error(y_actual, y_predicted):.4f}")
print(f"RMSE: {np.sqrt(mean_squared_error(y_actual, y_predicted)):.4f}")
print(f"R²:   {r2_score(y_actual, y_predicted):.4f}")

# Both methods give identical results! 🎯