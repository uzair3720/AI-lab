"""
Diagnostic Plots for Linear Regression
Checking the LINE assumptions visually
"""

import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import scipy.stats as stats

# Generate sample data
np.random.seed(42)
X = np.random.uniform(1, 10, 100).reshape(-1, 1)
y = 5 + 2 * X.ravel() + np.random.normal(0, 2, 100)

# Fit model
model = LinearRegression()
model.fit(X, y)
y_pred = model.predict(X)
residuals = y - y_pred

# ============================================================
# DIAGNOSTIC PLOT 1: Residuals vs Fitted (Linearity Check)
# ============================================================
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Residuals vs Fitted
axes[0, 0].scatter(y_pred, residuals, alpha=0.6, color='#4fc3f7',
                   edgecolors='white', linewidth=0.5)
axes[0, 0].axhline(y=0, color='#ff80ab', linewidth=1.5, linestyle='--')
axes[0, 0].set_xlabel('Fitted Values')
axes[0, 0].set_ylabel('Residuals')
axes[0, 0].set_title('Residuals vs Fitted (Linearity)')
axes[0, 0].grid(True, alpha=0.2)

# ============================================================
# DIAGNOSTIC PLOT 2: Q-Q Plot (Normality Check)
# ============================================================
stats.probplot(residuals, dist="norm", plot=axes[0, 1])
axes[0, 1].set_title('Q-Q Plot (Normality)')
axes[0, 1].get_lines()[0].set_color('#4fc3f7')
axes[0, 1].get_lines()[1].set_color('#ff80ab')
axes[0, 1].grid(True, alpha=0.2)

# ============================================================
# DIAGNOSTIC PLOT 3: Scale-Location (Homoscedasticity Check)
# ============================================================
sqrt_abs_res = np.sqrt(np.abs(residuals / np.std(residuals)))
axes[1, 0].scatter(y_pred, sqrt_abs_res, alpha=0.6, color='#69f0ae',
                   edgecolors='white', linewidth=0.5)
axes[1, 0].set_xlabel('Fitted Values')
axes[1, 0].set_ylabel('√|Standardized Residuals|')
axes[1, 0].set_title('Scale-Location (Homoscedasticity)')
axes[1, 0].grid(True, alpha=0.2)

# ============================================================
# DIAGNOSTIC PLOT 4: Histogram of Residuals
# ============================================================
axes[1, 1].hist(residuals, bins=20, color='#b388ff', alpha=0.7,
                edgecolor='white', density=True)
# Overlay normal curve
x_range = np.linspace(residuals.min(), residuals.max(), 100)
axes[1, 1].plot(x_range, stats.norm.pdf(x_range, 0, np.std(residuals)),
                color='#ff80ab', linewidth=2)
axes[1, 1].set_xlabel('Residuals')
axes[1, 1].set_ylabel('Density')
axes[1, 1].set_title('Histogram of Residuals (Normality)')
axes[1, 1].grid(True, alpha=0.2)

plt.suptitle('Diagnostic Plots — LINE Assumptions',
             fontsize=14, fontweight='bold')
plt.tight_layout()
plt.show()