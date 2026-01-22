game = True
stage = 1
choice = 0

while game:
    if stage == 1:

        choice = 0

        print("")
        print("*Beep* *Beep* *Beep*")
        input("")
        print("- Ugh, time to wake up I guess...")
        input("")
        print("*Growwwwrl*")
        input("")
        print("- I should go make myself a sandwich for breakfast.")
        input("")
        print("1) Go to the bathroom")
        print("2) Go to the kitchen")
        print("3) Close your eyes")

        while choice != 1 and choice != 2 and choice != 3:
            print("")
            choice = int(input(""))

        if choice == 1:
            print("While you are in the toilet you start getting sleepy and eventually you fall asleep.")
            input("")
            print("You get late to work, get fired and end up as a hikimori.")
            input("")
            stage = 5
        elif choice == 2:
            print("")
            stage = 2
        elif choice == 3:
            print("As you say to yourself to only slep for 5 more minutes you end up sleeping for 2 hours.")
            input("")
            print("You get late to work, get fired and end up as a hikimori.")
            input("")
            stage = 5

    elif stage == 2:

        choice = 0

        print("1) Open the microwave")
        print("2) Stare at the window")
        print("3) Open the fridge")

        while choice != 1 and choice != 2 and choice != 3:
            print("")
            choice = int(input(""))
        
        if choice == 1:
            print("Inside the microwave you fint the leftoves from yesterday, beans.")
            input("")
            print("As you find it convinient you heat up the beans and eat them all, something you would soon regret...")
            input("")
            print("On the subway heading to your office you find yourself needeing to hop off to the next stop and rush to the nearest toilet.")
            input("")
            print("After destroying the poor public toilet, you get late to work, get fired and end up as a hikimori.")
            input("")
            stage = 5
        elif choice == 2:
            print("While conteplating the nature you can see from the window you start wondering how would be to be a farmer.")
            input("")
            print("On a wip of emotion you decide to give up everything and start a new life as a farmer.")
            input("")
            stage = 6
        elif choice == 3:
            print("")
            stage = 3

    elif stage == 3:

        choice = 0

        print("1) Get bread, ham, tomatoes and cheese")
        print("2) Get bread, ham, tomatoes, pickles and cheese")

        while choice != 1 and choice != 2:
            print("")
            choice = int(input(""))

        if choice == 1:
            print("")
            print("After eating your just made sandwich you head to work.")
            input("")
            stage = 4
        elif choice == 2:
            print("After the second bite you happen to cross with one of the pickles you put on the sandwich.")
            input("")
            print("You start wondering why did you put pickles...")
            input("")
            print("You dont like pickles...")
            input("")
            print("Why did you even buy pickles in a first place...")
            input("")
            print("While you are stuck on this existential crisis hours keep passing...")
            input("")
            print("You get late to work, get fired and end up as a hikimori.")
            input("")
            stage = 5

    elif stage == 4:
        print("You get to live another day, congratulations!")
        game = False
    elif stage == 5:
        print("You lost")
        stage = 1
        input("Press enter to retry")
    elif stage == 6:
        print("Good ending?")
        stage = 1
        input("Press enter to restart")

