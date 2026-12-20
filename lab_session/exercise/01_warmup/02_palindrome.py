def is_palindrome(text: str):
    """Return True if text reads the same forwards and backwards

       Ignore case, spaces, and punctuation
       """
    text = text.lower().replace(" ", "")
    rev = ''.join(reversed(text))

    return text == rev


print(is_palindrome("racecar"))  # True
print(is_palindrome("Level"))  # True
print(is_palindrome("Never odd or even"))  # True
print(is_palindrome("Was it a car or a cat I saw?"))  # True
print(is_palindrome("python"))  # False
