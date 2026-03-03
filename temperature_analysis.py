# Name: Swetha Lakshme
# Roll Number: 
# Assignment: Python Loops & Automation - Subjective Question

print("===== Task 1: Find Maximum and Minimum =====")
temperatures = [28, 32, 35, 29, 31, 27, 30]
# Write your code here
maximum,minimum = temperatures[0],temperatures[0]
for i in temperatures:
    if i > maximum: maximum=i
    if i<minimum:minimum=i 
print("Highest Temperature:",str(maximum)+"°C")
print("Lowest Temperature:",str(minimum)+"°C")


print("\n===== Task 2: Count Hot Days =====")
temperatures = [28, 32, 35, 29, 31, 27, 30]
# Write your code here
hot=0
for i in temperatures:
    if i>30:
        hot+=1
    else:
        continue
print("Hot Days (>30°C):",hot)


print("\n===== Task 3: Alert System =====")
temperatures = [28, 32, 35, 40, 31, 33, 30]
# Write your code here
h=0
d=1
for i in range(0, len(temperatures)):
    if temperatures[i]>=40:
        d=i+1
        break
    if temperatures[i]>30:
        h+=1
print("Hot Days before alert:",h)
print("Alert! Extreme temperature 40°C detected on Day",d)
