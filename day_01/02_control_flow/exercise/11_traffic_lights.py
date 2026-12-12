# Ask the user input for a color
color_input = input("Please enter a color: ")
print("*"*40)
# TODO: Print the following depending on the color input
# "green"   -> print "Go"
# "yellow"  -> print "Wait..."
# "red"     -> print "Stop"

if color_input=="greent":
    print("\t\t\t\tGo")

elif color_input=="yellow":
    print("\t\tWait......")

elif color_input=="red":
    print("\t\t\t\tStop")
else:
    print("\t\t\t\tInvalid")
print("*"*40)