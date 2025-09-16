"""
Create a List: Start by creating a list named days that includes all seven days of the week.
Initialize an Empty List: Create an empty list called steps to store the number of steps taken each day.
User Input: Using a loop, ask the user to enter the number of steps they took for each day.
Store Steps: Append the user's input to the steps list.
Display Daily Steps: Show the user the steps recorded for each day.
Total Steps: Calculate and display the total number of steps taken in the week.
Average Steps: Calculate and display the average steps.
"""
days = ["Sunday", "Monday", "Tuesday", "Wendsday", "Thursday", "Friday", "Saturday"]
step = []
total = 0
for day in days:
    steps = int(input(f"please eanter the average steps yout took on {day}: "))
    step.append(steps)

for my_steps in step:
    print(my_steps)
    total = total + my_steps

print(total)
print(f"your total steps taken: {total}")

print(f"your average steps were: {total / len(step)}")