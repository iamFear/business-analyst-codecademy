# Linear regression in Python: predicting car sales

## 1. Start with a real-world question

Imagine you run a car dealership. You want to estimate how many cars you might
sell next month based on your advertising budget.

**Linear regression finds the straight line that best describes the relationship
between a numerical input and a numerical output.**

In this example:

- **Input (`x`), also called a feature:** monthly advertising spending, in thousands of dollars.
- **Output (`y`), also called the target:** number of cars sold that month.
- **One observation:** one month's spending and sales.

We will use invented, realistic-looking data to demonstrate the method. These are
not actual dealership records, and the results are not a real sales forecast.

## 2. Collect matching observations

| Month | Advertising ($1,000s) | Cars sold |
|---|---:|---:|
| January | 1 | 12 |
| February | 2 | 15 |
| March | 3 | 14 |
| April | 4 | 20 |
| May | 5 | 23 |
| June | 6 | 25 |
| July | 7 | 24 |
| August | 8 | 30 |
| September | 9 | 32 |
| October | 10 | 33 |

Notice that sales generally rise with advertising, but not perfectly. Real data
usually contains variation that a straight line cannot explain.

In Python, keep corresponding values at the same list index:

```python
advertising = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
cars_sold = [12, 15, 14, 20, 23, 25, 24, 30, 32, 33]
```

For example, `advertising[0]` is `1` ($1,000) and `cars_sold[0]` is `12`.

## 3. Understand the line we want to learn

The model has this equation:

```text
predicted_sales = intercept + slope × advertising
```

- **Slope:** how much predicted sales change when advertising increases by
  $1,000.
- **Intercept:** what the line predicts when advertising spending is zero.
  This is a mathematical starting point, not necessarily a realistic estimate
  if zero spending is outside your data.

Training the model means calculating the slope and intercept from past data.

## 4. Reserve some data for an honest check

Use the first eight months for **training** and the last two for **testing**.

- The training data teaches the model its line.
- The test data checks predictions against sales the model did not see during training.

Keeping later months for testing imitates forecasting the future. Do not use
their sales values when calculating the line. Using information that would not
be available at prediction time is called **data leakage**.

Two test months are enough for this demonstration, but far too few to judge a
production forecasting model reliably.

## 5. Calculate the best-fitting line

For one input, we can calculate the line directly using built-in Python.
No machine-learning library is needed.

First calculate the average training spending (`mean_x`) and average training
sales (`mean_y`). Then use:

```text
slope = sum((x - mean_x) × (y - mean_y)) / sum((x - mean_x)²)
intercept = mean_y - slope × mean_x
```

Here, `sum` means “add this quantity across all training observations.”
In Python, multiplication is `*` and squaring is `** 2`.

The numerator measures whether spending and sales move together. The denominator
measures how much spending varies. If all spending values were identical, its
value would be zero and we could not learn a slope this way.

These formulas implement **ordinary least squares**. They choose the line with
the smallest total squared prediction error on the training data:

```text
error = actual_sales - predicted_sales
total_squared_error = sum(error²)
```

Squaring prevents positive and negative errors from canceling each other and
gives larger mistakes more weight. This direct solution does not require a
training loop or gradient descent.

## 6. Run the complete Python example

Save the following code as `car_sales_regression.py`, then run:

```sh
python3 car_sales_regression.py
```

```python
# Each position represents the same month in both lists.
# Advertising is measured in thousands of dollars.
advertising = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
cars_sold = [12, 15, 14, 20, 23, 25, 24, 30, 32, 33]

# Train on earlier months. Keep later months separate for testing.
train_x = advertising[:8]
train_y = cars_sold[:8]
test_x = advertising[8:]
test_y = cars_sold[8:]

# Find the center of the training observations.
mean_x = sum(train_x) / len(train_x)
mean_y = sum(train_y) / len(train_y)

# zip pairs each spending value with its matching sales value.
numerator = sum(
    (x - mean_x) * (y - mean_y)
    for x, y in zip(train_x, train_y)
)
denominator = sum((x - mean_x) ** 2 for x in train_x)

# A slope cannot be learned unless the spending values vary.
if denominator == 0:
    raise ValueError("Training advertising values must not all be identical.")

slope = numerator / denominator
intercept = mean_y - slope * mean_x


def predict_sales(advertising_thousands):
    # Apply the learned line to a new advertising budget.
    return intercept + slope * advertising_thousands


print(f"Model: sales = {intercept:.2f} + {slope:.2f} * advertising")

# Compare predictions with actual sales for the held-out months.
absolute_errors = []
baseline_errors = []
for spending, actual in zip(test_x, test_y):
    predicted = predict_sales(spending)
    absolute_errors.append(abs(actual - predicted))

    # A simple baseline always predicts the training average sales.
    baseline_errors.append(abs(actual - mean_y))
    print(
        f"Budget: ${spending * 1000:,.0f} | "
        f"Predicted: {predicted:.2f} | Actual: {actual}"
    )

# Mean absolute error is the average size of a prediction mistake.
mae = sum(absolute_errors) / len(absolute_errors)
baseline_mae = sum(baseline_errors) / len(baseline_errors)
print(f"Test MAE: {mae:.2f} cars")
print(f"Baseline MAE: {baseline_mae:.2f} cars")

# Example planning question: what if next month's budget is $7,500?
new_budget = 7.5
forecast = predict_sales(new_budget)
print(f"Forecast for ${new_budget * 1000:,.0f}: {forecast:.2f} cars")
```

## 7. Interpret the output

You should see:

```text
Model: sales = 9.29 + 2.46 * advertising
Budget: $9,000 | Predicted: 31.46 | Actual: 32
Budget: $10,000 | Predicted: 33.93 | Actual: 33
Test MAE: 0.73 cars
Baseline MAE: 12.12 cars
Forecast for $7,500: 27.77 cars
```

- The slope of approximately **2.46** means the line predicts about 2.46 more
  cars for every additional $1,000 of advertising.
- For a **$7,500 budget**, the prediction is about **28 cars**. Fractional
  predictions represent an estimated average, even though actual cars are whole units.
- The **mean absolute error (MAE)** is about **0.73 cars**: the average absolute
  mistake across the two test months. Lower is better.
- The baseline simply guesses the training average every time. The regression
  beats that baseline on these sample test months.

The displayed coefficients are rounded for readability; the calculations use
their full precision. MAE is not a guarantee or a prediction interval for the
next month.

## 8. Know what this example cannot tell you

- **Association is not causation.** Higher advertising and higher sales may occur
  together because of other factors. This line does not prove that extra spending
  causes the predicted increase.
- **Sales depend on more than advertising.** Prices, inventory, seasonality,
  promotions, and the economy can matter. Multiple linear regression uses more
  than one input to model some of these influences.
- **Straight lines have limits.** Advertising may produce diminishing returns.
  A large budget increase might not follow the same pattern.
- **Avoid trusting distant extrapolations.** The training budgets range from
  $1,000 to $8,000. Even the test budgets are outside that range, so they test
  modest extrapolation. A $100,000 prediction would be especially unreliable.
- **Check real records carefully.** Match budgets and sales by month, investigate
  missing values, and consider whether advertising affects later months.

## 9. Try it yourself

1. Change `new_budget` to `5`. Predict the result before running the code.
2. Change one training sales value and rerun. Watch the slope and forecast change.
3. Change only a test sales value. The line should stay the same, but MAE may change.
4. With real dealership records, train on earlier months and evaluate on later
   months. Compare against a useful baseline, such as last month's sales.

**The workflow:** collect paired observations → split training and test data →
fit a line → evaluate unseen predictions → use cautiously for new predictions.
