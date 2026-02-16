import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Data Setup (Ensuring 'grp' is defined to avoid NameError)
np.random.seed(0)
df = pd.DataFrame({
    "subcategory": np.random.choice([f"subcat_{i}" for i in range(1, 21)], size=1000),
    "price": np.random.lognormal(mean=3.0, sigma=0.8, size=1000),
    "rating": np.clip(np.random.normal(loc=4.0, scale=0.6, size=1000), 1, 5)
})

grp = df.groupby("subcategory", as_index=False).agg(
    avg_price=("price", "mean"),
    avg_rating=("rating", "mean")
)

# 2. Setup Figure
fig, ax = plt.subplots(figsize=(8, 6))

# Scatter Plot
ax.scatter(grp['avg_price'], grp['avg_rating'], alpha=0.7, edgecolors='none')

# Log Scale
ax.set_xscale('log')

# 3. Generating the BLUE Center Line
x = grp['avg_price']
y = grp['avg_rating']
coeffs = np.polyfit(np.log10(x), y, 1)
polynomial = np.poly1d(coeffs)

x_range = np.linspace(x.min(), x.max(), 100)
y_fit = polynomial(np.log10(x_range))

# --- CHANGE COLOR TO BLUE HERE ---
ax.plot(x_range, y_fit, color='tab:blue', linewidth=2)

# 4. Adding the BLUE Shaded Area
# Match the color to the line for a consistent look
ax.fill_between(x_range, y_fit - 0.015, y_fit + 0.015, color='tab:blue', alpha=0.2)

# 5. Formatting
ax.set_title('Avg Price vs Rating by Subcategory')
ax.set_xlabel('Avg Price (log scale)')
ax.set_ylabel('Avg Rating')
ax.grid(True, linestyle='--', alpha=0.3)

plt.show()