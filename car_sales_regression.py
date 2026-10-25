# Linear regression: predict car sales from advertising spending.
# This invented dataset is for learning, not a real sales forecast.
# Run this file with: python3 car_sales_regression.py

# Step 1: Collect matching observations.
# Each position represents the same month in both lists.
# Advertising is measured in thousands of dollars: 1 means $1,000.
advertising = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
cars_sold = [12, 15, 14, 20, 23, 25, 24, 30, 32, 33]

# Step 2: Separate training data from test data.
# Learn from the first eight months; reserve the last two for checking.
# Their sales values must not influence the line we learn.
train_x = advertising[:8]
train_y = cars_sold[:8]
test_x = advertising[8:]
test_y = cars_sold[8:]

# Step 3: Calculate the average spending and sales in the training data.
# sum adds the values, and len counts how many values there are.
mean_x = sum(train_x) / len(train_x)
mean_y = sum(train_y) / len(train_y)

# Step 4: Calculate the slope of the best-fitting line.
# zip pairs each spending value with its matching sales value.
# The numerator measures how spending and sales vary together.
numerator = sum(
    (x - mean_x) * (y - mean_y)
    for x, y in zip(train_x, train_y)
)
# The denominator measures how much spending varies around its average.
denominator = sum((x - mean_x) ** 2 for x in train_x)

# We cannot divide by zero or learn a slope if all budgets are identical.
if denominator == 0:
    raise ValueError("Training advertising values must not all be identical.")

slope = numerator / denominator

# Step 5: Calculate the intercept to make the line pass through the averages.
# Our equation is: predicted_sales = intercept + slope * advertising.
# These formulas choose the line with the smallest total squared training error.
intercept = mean_y - slope * mean_x


# Step 6: Put the prediction equation in a reusable function.
def predict_sales(advertising_thousands):
    # Use full-precision coefficients; round only when displaying results.
    return intercept + slope * advertising_thousands


print(f"Model: sales = {intercept:.2f} + {slope:.2f} * advertising")

# Step 7: Predict sales for the two months held out of training.
absolute_errors = []
baseline_errors = []
for spending, actual in zip(test_x, test_y):
    predicted = predict_sales(spending)
    # abs makes each mistake positive so opposite mistakes cannot cancel out.
    absolute_errors.append(abs(actual - predicted))

    # Compare our model with a simple guess: always use average training sales.
    baseline_errors.append(abs(actual - mean_y))
    print(
        f"Budget: ${spending * 1000:,.0f} | "
        f"Predicted: {predicted:.2f} | Actual: {actual}"
    )

# Step 8: Calculate mean absolute error (MAE) for both approaches.
# MAE is the average size of a mistake, measured in cars. Lower is better.
mae = sum(absolute_errors) / len(absolute_errors)
baseline_mae = sum(baseline_errors) / len(baseline_errors)
print(f"Test MAE: {mae:.2f} cars")
print(f"Baseline MAE: {baseline_mae:.2f} cars")

# Step 9: Estimate sales for a new advertising budget of $7,500.
# A fractional prediction describes an estimated average, not part of a car.
new_budget = 7.5
forecast = predict_sales(new_budget)
print(f"Forecast for ${new_budget * 1000:,.0f}: {forecast:.2f} cars")

# Remember: two test months are too few to evaluate a real forecasting model.
# The relationship does not prove that advertising causes increased sales.
# Predictions far outside the training budgets ($1,000-$8,000) are unreliable.
