# Linear Regression Project
# Project requirements and step-by-step implementations will be added here.

# Reggie is a mad scientist who has been hired by the local fast
#  food joint to build their newest ball pit in the play area. 
# As such, he is working on researching the bounciness of different 
# balls so as to optimize the pit. He is running an experiment to bounce 
# different sizes of bouncy balls, and then fitting lines to the data 
# points he records. He has heard of linear regression, but needs your 
# help to implement a version of linear regression in Python.

# Linear Regression is when you have a group of points on a graph
# , and you find a line that approximately resembles that group of points.
#  A good Linear Regression algorithm minimizes the error, or the distance
#  from each point to the line. A line with the least error is the line that
#  fits the data the best. We call this a line of best fit.

# In this project, you’ll combine your knowledge of loops, lists, 
# and arithmetic to create a function that will find a line of best
#  fit when given a set of data.

# Task 1
# Write your get_y() function here
def get_y(m, b, x):
    # Multiply the slope by x, then add the intercept to find y on the line.
    return m * x + b


# Uncomment each print() statement to check your work. Each of the following should print True
# print(get_y(1, 0, 7) == 7)
# print(get_y(5, 10, 3) == 25)


# Tasks 2 and 3
# Write your calculate_error() function here
def calculate_error(m, b, point):
    # A point stores its x-value first and its y-value second.
    x_point = point[0]
    y_point = point[1]

    # Find the line's y-value at the same x-position as the point.
    y_line = get_y(m, b, x_point)
    distance = y_line - y_point

    # Return the vertical distance as a nonnegative number.
    return abs(distance)


# Task 4
# Uncomment each print() statement and check the output against the expected result

# this is a line that looks like y = x, so (3, 3) should lie on it. thus, error should be 0:
# print(calculate_error(1, 0, (3, 3)))

# # the point (3, 4) should be 1 unit away from the line y = x:
# print(calculate_error(1, 0, (3, 4)))

# # the point (3, 3) should be 1 unit away from the line y = x - 1:
# print(calculate_error(1, -1, (3, 3)))

# # the point (3, 3) should be 5 units away from the line y = -x + 1:
# print(calculate_error(-1, 1, (3, 3)))


# Task 5
# Write your calculate_all_error() function here
def calculate_all_error(m, b, points):
    # Start at zero because no point errors have been added yet.
    total_error = 0

    # Calculate each point's error and add it to the running total.
    for point in points:
        total_error += calculate_error(m, b, point)

    # Return only after every point has been included.
    return total_error

# Task 6
# Uncomment each print() statement and check the output against the expected result
datapoints = [(1, 1), (3, 3), (5, 5), (-1, -1)]

# every point in this dataset lies upon y=x, so the total error should be zero:
print(calculate_all_error(1, 0, datapoints))

# every point in this dataset is 1 unit away from y = x + 1, so the total error should be 4:
print(calculate_all_error(1, 1, datapoints))

# every point in this dataset is 1 unit away from y = x - 1, so the total error should be 4:
print(calculate_all_error(1, -1, datapoints))

# the points in this dataset are 1, 5, 9, and 3 units away from y = -x + 1, respectively, so total error should be
# 1 + 5 + 9 + 3 = 18
print(calculate_all_error(-1, 1, datapoints))


# Tasks 8 and 9
# range stops before 101, so it includes every integer from -100 to 100.
# Dividing each integer by 10 gives slopes from -10 to 10 in steps of 0.1.
possible_ms = [m / 10 for m in range(-100, 101)]
# Include integers from -200 through 200, then divide by 10 to get
# intercepts from -20 to 20 in steps of 0.1.
possible_bs = [b / 10 for b in range(-200, 201)]


# Task 10
datapoints = [(1, 2), (2, 0), (3, 4), (4, 4), (5, 3)]


# Tasks 11 and 12
# Start at infinity so the first calculated error will be smaller.
smallest_error = float("inf")

# These starting values will hold the slope and intercept of the best line.
best_m = 0
best_b = 0

# Try every intercept for each slope so every possible pair is checked.
for m in possible_ms:
    for b in possible_bs:
        # Measure the total error for this line against all the datapoints.
        error = calculate_all_error(m, b, datapoints)

        # Save this line only if its error is smaller than the best so far.
        if error < smallest_error:
            best_m = m
            best_b = b
            smallest_error = error


# Task 13
# Print the final results once, after both loops have finished.
print(best_m)
print(best_b)
print(smallest_error)

# Use the best-fitting line to predict the bounce height for a 6 cm ball.
print(get_y(0.4, 1.6, 6))
