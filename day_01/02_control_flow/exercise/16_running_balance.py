total = 0
running = True

while running:
    command = input("Provide command: ")

    if command == "add":
        print("Enter Number:")
        num =int(input())
        total = num+total
        print("Total", total)

    if command == "sub":
        print("Enter Number:")
        num2=int(input())
        total = total-num2
        print("Total", total)

    elif command == "exit":
        running = False
