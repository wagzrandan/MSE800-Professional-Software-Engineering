#Getting user input for bug Details
projectName=input("\nEnter the project name: ")
budID=input("Enter the budget ID: ")
bugDescription=input("Enter the bug description: ")
print()

#ENter bug informatiom
bugServerityScore=int(input("Enter the bug serverity score(1-5): "))
reproducible=input("Is the bug reproducible? (yes/no): ").lower()
print()
estimatedTime=float(input("Enter the estimated hours to fix the bug: "))
hourlyRate=float(input("Enter the developer's hourly rate: "))
print()

print()

#Calculating the estimated fixing cost
estimatedFixingCost = estimatedTime * hourlyRate
testingTime = estimatedTime * 0.25
totalTime = estimatedTime + testingTime
totalCost = totalTime * hourlyRate

#Check the conditions
critical_or_not = bugServerityScore >= 4
more_than_8_hours = estimatedTime > 8
total_cost_exceeds_1000 = totalCost > 1000
urgent = critical_or_not and reproducible == "yes" 

print("======Bug Report Summary=====")
print(f"Project Name: {projectName}")
print(f"Bug ID: {budID}")
print(f"Bug Description: {bugDescription}")


print(f"Bug Severity Score: {bugServerityScore}")
print(f"Is the Bug Reproducible? {reproducible}")

print()
print(f"Estimated Time to Fix: {estimatedTime} hours")
print(f"Testing Time (25% of Estimated Time): {testingTime:.2f} hours")
print(f"Total Development Time: {totalTime} hours")
print()

print(f"Developer's Hourly Rate: ${hourlyRate:.2f}")
print(f"Fixing Cost: ${estimatedFixingCost:.2f}")
print(f"Total Estimated Cost with Testing: ${totalCost:.2f}")

print("\n========Bug Report Summary===========\n")
print()
print(f"Is the Bug Critical? {critical_or_not}")
print(f"Is the Bug Taking More Than 8 Hours? {more_than_8_hours}")
print(f"Does the Total Cost Exceed $1000? {total_cost_exceeds_1000}")
print(f"Is the Bug Urgent? {urgent}")
print("\n=================================")
print("Thank you for using the Bug Tracking System!\n")

