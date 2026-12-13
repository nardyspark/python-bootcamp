string = input('Enter string: ')
special_count = 0
special_char = '!@#$%^&*()'
for s in string:
    if s in special_char:

        special_count += 1

print(special_count)
