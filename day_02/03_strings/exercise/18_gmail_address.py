# Ask the user for an input
email_input = input("Enter your email address: ")
gmail = email_input.endswith("gmail.com")
# TODO: If valid gmail address
if gmail:
    print("This is a valid gmail address")

else:
    print("This is NOT a valid gmail address")

