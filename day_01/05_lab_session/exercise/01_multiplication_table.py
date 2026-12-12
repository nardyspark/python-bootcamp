# TODO: Ask the user for an integer input
number = 10
num = int(input())
product=1
# TODO: Print the multiplication table for that number
for i in range(number):
    product=number*(i+1)
    print(num, "*", i+1, "=", product)

"""
Example:
number = 38

3 x 1 = 3
3 x 2 = 6
3 x 3 = 9
3 x 4 = 12
3 x 5 = 15
3 x 6 = 18
3 x 7 = 21
3 x 8 = 24
3 x 9 = 27
3 x 10 = 30
"""
