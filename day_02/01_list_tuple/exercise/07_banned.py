banned_words = ("moist", "break", "raise")

# TODO: Ask the user for a word
# TODO: If the word is in banned_words, say "Banned"

status = True
while status:
    ban = input()
    if ban in banned_words:
        print("Banned")
    else:
        print("Good")

