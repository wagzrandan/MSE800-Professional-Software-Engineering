full_name = input("Enter your full name: ")

spaces = full_name.find(" ")

fname = full_name[:spaces]
lname= full_name[spaces+1:]

print(fname.capitalize() + " " + lname.capitalize())