# Name: [Pritee Kamble]
# Roll Number: [iitp_aimlm_2602381]
# Assignment: Python Loops & Automation - Subjective Question

print("===== Task 1: Find Maximum and Minimum =====")
temperatures = [28, 32, 35, 29, 31, 27, 30]
# min and max value for temperature
high_temp = max(temperatures)
low_temp = min(temperatures)

for temp in temperatures:
  if temp > high_temp:
    high_temp = temp
  elif temp < low_temp:
    low_temp = temp

print(f"Maximum Temperature: {high_temp}°C")
print(f"Minimum Temperature: {low_temp}°C")



print("\n===== Task 2: Count Hot Days =====")
temperatures = [28, 32, 35, 29, 31, 27, 30]
hot_days = 0
for temp in temperatures:
  if temp <= 30:
    continue
  hot_days += 1
print(f"Number of hot days: {hot_days}")

print("\n===== Task 3: Alert System =====")
temperatures = [28, 32, 35, 40, 31, 33, 30]
hot_days = 0
day = 0

for temp in temperatures:
  day += 1
  if temp >= 40:
    print(f"Hot days before alsert: {hot_days}")
    print(f"Alert! Temperature of {temp}°C reached on day {day}")
    break

  if temp > 30:
    hot_days += 1