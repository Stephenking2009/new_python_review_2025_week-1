# Goal: show how input works, type conversion, and basic math output.


print("Welcome! We'll do some math.\n")

name = input("whats your name? ")
print(f"Hi, {name}! lets do some math.\n")
#ask for your birthday
#ask for faovroite food
#ask for two numbers
birthday = input("whats your birthday? ")
print(f"Hi, {birthday}! Happy birthday!\n")

food = input("whats your faovite food? ")
print(f"Hi, {food}! Me too!\n")

number = input("Give me two numbers")
print(f"number?, {number} good.\n")

print(f"your birthday is {birthday} and your favorite food is {food}")

# Get two numbers from the user and ask for their name to personalize the experience
















# Student  notes (say out loud):

        # “input() is always text. That’s why we convert.”

        # “float() lets us do decimal math; int() is only whole numbers.”

        # “Division by zero crashes programs—so we check first.”

        # “{value:.2f} rounds to 2 decimals right in the f-string.”

# Common pitfalls to point out:

        # Forgetting to cast → "3" + "4" becomes "34" (string concatenation)

        # Using ^ for exponent (Python uses **)

        # Missing quotes around string literals

        # Forgetting the f in f-strings