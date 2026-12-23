import calendar

# Input month and year
year = int(input("Enter year: "))
month = int(input("Enter month (1-12): "))

# Get the weekday of the first day (0 = Monday, 6 = Sunday)
day_index = calendar.weekday(year, month, 1)

# List of weekday names
days = ["Monday", "Tuesday", "Wednesday", "Thursday",
        "Friday", "Saturday", "Sunday"]

# Print result
print("First day of", month, year, "is", days[day_index])