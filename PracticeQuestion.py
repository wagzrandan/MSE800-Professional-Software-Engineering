def extract_name():
    # Get the user's full name
    fullName = input("Enter your first and last name: ")

    # Find the space between the names
    splitPosition = fullName.find(" ")

    # Extract the first and last names
    givenName = fullName[:splitPosition]
    familyName = fullName[splitPosition + 1:]

    # Capitalize both names
    givenName = givenName.capitalize()
    familyName = familyName.capitalize()

    return givenName, familyName


def display_greeting():
    first, last = extract_name()

    # Display the greeting
    print(f"Hi {first} {last}")


# Run the program
display_greeting()