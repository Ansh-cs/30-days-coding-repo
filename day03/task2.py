# importing numpy
import numpy as np

# creating numpy arrays of screen time and days
screen_time = np.array([326, 235, 41, 149, 354, 60, 202])
days = np.array(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])

# finding mean, maximum and minimum
mean_time = np.mean(screen_time)
max_time = np.max(screen_time)
min_time = np.min(screen_time)

# finding the best day of my screen time
best_day = days[np.argmin(screen_time)]

# percentage difference between best and worst day
percentage_diff = ((max_time - min_time) / min_time) * 100

# converting screen time from minutes to hours
hours = screen_time / 60

# printing all the values
print(f"screen time in minutes: {screen_time}")
print(f"Mean: {mean_time}")
print(f"Maximum: {max_time}")
print(f"Best day: {best_day}")
print(f"Percentage difference between your best and worst day: {percentage_diff}%")
print(f"screen time conversion to hours:\n {hours}")

# I was surprised that my screen time was only 41 minutes on wednesday and 354 minutes on friday, this shows a large difference
# Now I think I use my phone moderately