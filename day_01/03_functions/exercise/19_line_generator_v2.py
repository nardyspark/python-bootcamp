"""
    TODO: Create a function `line_generator` that has a parameter `number` and prints the following:
	Line 1
	Line 2
	...
	Line number
"""
def line_generator(line):
    for i in range(line):
        print("Line ",i+1)
number=int(input())
line_generator(number)

