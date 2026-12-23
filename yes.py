points = 0
question = 0

print("You step into a small, enclosed room. In front of you appears a glowing screen, illuminating the peeling wallpaper.")
print("Would you like to investigate further?")

while True: 

    answer = input("Yes/No: ").lower().strip()
    if answer == "yes":
        print("As you step closer, the muddled words on the screen sharpen.")
        print("Welcome to my quiz! There will be five multiple-choice questions displayed on this screen, each correct answer will earn you one point. Your skill level will be ranked once you finish, and then you may leave.")

        print("First question! Which planet is closest to the sun?")
        print("A: Venus")
        print("B: Mercury")
        print("C: Mars")
        print("D: Neptune")

        while True: 
            l = input("A-D: ").lower().strip()
            if l in ("a", "c", "d"):
                print("Sorry, that's incorrect.")
                break
            elif l == "b":
                print("Good job!")
                points += 1
                break
            else:
                print("Invalid answer. Please try again.")

        print("Next up, what is the largest organ in the human body?")
        print("A: Heart")
        print("B: Brain")
        print("C: Skin")
        print("D: Lungs")
        
        while True: 
            i = input("A-D: ").lower().strip()
            if i in ("a", "b", "d"):
                print("Sorry, that's incorrect.")
                break
            elif i == "c":
                print("That's right!")
                points += 1
                break
            else:
                print("Invalid answer. Please try again.")
        
        print("Which country hosted the first modern Olympics in 1896?")
        print("A: France")
        print("B: Greece")
        print("C: England")
        print("D: Italy")
            
        while True: 
            g = input("A-D: ").lower().strip()
            if g in ("a", "c", "d"):
                print("Sorry, that's incorrect.")
                break
            elif g == "b":
                print("Excellent!")
                points += 1
                break
            else:
                print("Invalid answer. Please try again.")

        print("What does CPU stand for?")
        print("A: Central Processing Unit")
        print("B: Computer Personal Unit")
        print("C: Central Program Utility")
        print("D: Core Processing Unit")

        while True: 
            f = input("A-D: ").lower().strip()
            if f in ("b", "c", "d"):
                print("Sorry, that's incorrect.")
                break
            elif f == "a":
                print("That is the correct answer!")
                points += 1
                break
            else:
                print("Invalid answer. Please try again.")

        print("In what year did the Titanic sink?")
        print("A: 1905")
        print("B: 1912")
        print("C: 1918")
        print("D: 1923")

        while True: 
            p = input("A-D: ").lower().strip()
            if p in ("a", "c", "d"):
                print("Sorry, that's incorrect.")
                break
            elif p == "b":
                print("Yes! Nice job.")
                points += 1
                break
            else:
                print("Invalid answer. Please try again.")

        print("Your final score is " + str(points) + " out of 5!")

        if points == 1 or points == 2:
            print("Aw, that makes you a beginner, but that's still really good!")
        elif points == 3 or points == 4:
            print("Wow! You're rated as intermediate! Good job!")
        elif points == 5:
            print("...A full score? On my quiz? Impossible! You're either a really big nerd or a cheater! Good job anyways :)")
        elif points == 0:
            print("How did you get all of them wrong... My quiz really wasn't that hard... Great effort for trying though!")
        else:
            print("What... how?")

        print("Thank you for playing my quiz! See you next time... ")
        if points == 5:
            print("You're still a nerd by the way!")

        break

    elif answer == "no":
        print("Okay, this is goodbye, then. I'm sure we'll meet again.")
        break
    else:
        print("Invalid answer. Please try again.")