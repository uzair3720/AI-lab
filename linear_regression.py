# ============================================================
# SIMPLE LINEAR REGRESSION
# Artificial Intelligence Lab
# ============================================================

# Import required libraries
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression


# ============================================================
# STEP 1: PREPARE THE DATASET
# ============================================================

# Independent variable (X)
# Years of experience
experience = np.array([1, 2, 3, 4, 5])

# Dependent variable (Y)
# Salary in thousands
salary = np.array([40,55,60,75,85])


print("Dataset")
print("----------------------")
print("Experience:", experience)
print("Salary:", salary)


# ============================================================
# SIMPLE LINEAR REGRESSION FROM SCRATCH
# ============================================================

def linear_regression(x,y):

    """
    Calculate Linear Regression using formulas

    Formula:

    β₁ = Σ(x−x̄)(y−ȳ) / Σ(x−x̄)²

    β₀ = ȳ − β₁x̄

    Returns:
        β₀ → intercept
        β₁ → slope
    """

    # Total data points
    n = len(x)

    
    # --------------------------------------------------------
    # Step 1: Calculate means
    # --------------------------------------------------------

    mean_x = np.mean(x)
    mean_y = np.mean(y)

    print("\nMean values")
    print("----------------------")
    print("Mean of x =",mean_x)
    print("Mean of y =",mean_y)


    # --------------------------------------------------------
    # Step 2: Calculate slope β₁
    # --------------------------------------------------------

    numerator = np.sum(
        (x-mean_x)*(y-mean_y)
    )

    denominator = np.sum(
        (x-mean_x)**2
    )

    beta_1 = numerator/denominator


    print("\nSlope Calculation")
    print("----------------------")
    print("Numerator =",numerator)
    print("Denominator =",denominator)
    print("β₁ =",beta_1)


    # --------------------------------------------------------
    # Step 3: Calculate intercept β₀
    # --------------------------------------------------------

    beta_0 = mean_y-(beta_1*mean_x)

    print("\nIntercept")
    print("----------------------")
    print("β₀ =",beta_0)

    
    return beta_0,beta_1


# Run algorithm
beta_0,beta_1 = linear_regression(
    experience,
    salary
)


print("\nFinal Model")
print("----------------------")
print(
f"ŷ = {beta_0:.2f} + {beta_1:.2f}x"
)



# ============================================================
# PREDICTION FUNCTION
# ============================================================

def predict(x,beta_0,beta_1):

    """
    Predict output values

    Formula:
    ŷ = β₀ + β₁x
    """

    return beta_0+(beta_1*x)



# ============================================================
# PREDICTIONS
# ============================================================

print("\nPredictions")
print("----------------------")

# Predict training values
y_pred = predict(
    experience,
    beta_0,
    beta_1
)


for i in range(len(experience)):

    residual = salary[i]-y_pred[i]

    print(
    f"x={experience[i]} "
    f"Actual={salary[i]} "
    f"Predicted={y_pred[i]:.2f} "
    f"Residual={residual:.2f}"
    )


# Predict new value
new_experience = 6

prediction = predict(
    new_experience,
    beta_0,
    beta_1
)

print(
f"\nPredicted salary for "
f"{new_experience} years experience:"
)

print(
f"{prediction:.2f} thousand"
)



# ============================================================
# SCIKIT LEARN IMPLEMENTATION
# ============================================================

print("\nUsing sklearn")
print("----------------------")


# Convert X into 2D array
# sklearn requires this format
X = experience.reshape(-1,1)

y = salary


# Create model
model = LinearRegression()


# Train model
model.fit(X,y)


# Extract parameters
beta_0_sk = model.intercept_

beta_1_sk = model.coef_[0]


print(
f"β₀ = {beta_0_sk:.2f}"
)

print(
f"β₁ = {beta_1_sk:.2f}"
)

print(
f"Model: "
f"ŷ={beta_0_sk:.2f}+{beta_1_sk:.2f}x"
)



# ============================================================
# VISUALIZATION
# ============================================================

plt.figure(figsize=(10,6))


# Plot original points
plt.scatter(
    experience,
    salary,
    s=100,
    label="Actual Data"
)


# Generate regression line
x_line=np.linspace(
    0,
    7,
    100
)

y_line=predict(
    x_line,
    beta_0,
    beta_1
)


# Plot regression line
plt.plot(
    x_line,
    y_line,
    linewidth=3,
    label="Regression Line"
)


# Draw residuals
for i in range(len(experience)):

    plt.plot(
        [experience[i],experience[i]],
        [salary[i],y_pred[i]]
    )


# Labels
plt.xlabel(
"Years of Experience"
)

plt.ylabel(
"Salary (thousand)"
)

plt.title(
"Simple Linear Regression"
)

plt.legend()

plt.grid(True)

plt.show()