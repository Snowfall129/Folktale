answer = input("What's your name? ")
print("Hello, " + answer + "!")

fc = answer[0].lower()

print("The first letter of your name...")

if fc == "a" or fc == "e" or fc == "i" or fc == "o" or fc == "u":
    print("It's a vowel!")
elif fc == "y":
    print("It's both!")
else:
    print("It's a consonant!")


counter = 1
while counter <= 10:
    print(counter)
    counter = counter + 1
