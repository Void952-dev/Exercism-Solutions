import random

drgHP = random.randint(1, 10)
heroHP = random.randint(1, 10)
turn = 0

print("Hero! The Dragon arrived, HELP US!")

while True:

    # Dragon special attack every 3 turns
    if turn % 3 == 0:
        print("The Dragon will burn you! DEFEND NOW!")

        answ = input("What will you do? (ATK/DEF): ").upper()

        if answ == "ATK":
            print("YOU DIED")
            break
        elif answ == "DEF":
            print("You blocked the fire breath!")
    else:
        answ = input("What will you do? \n(ATK/DEF): ").upper()

        heroAtk = random.randint(1, 5)
        drgAtk = random.randint(1, 5)

        if answ == "ATK":
            drgHP -= heroAtk
            print("The Dragon has", drgHP, "HP. You did to him ", heroAtk," damage!")

            if drgHP <= 0:
                print("Congratulations Hero, the beast has fallen! HOORAY!")
                break

            heroHP -= drgAtk
            print("Hero, you have", heroHP, "HP, you've been hit for", drgAtk," damage!")

        elif answ == "DEF": 
            print("You are safe for now, Hero.")


        if heroHP <= 0:
            print("YOU DIED")
            break
        
    if answ == "RUN":
        print("You abadoned the small villageg of Aberia to its demise, \none thing is surtain, that is one way to survive")
        break


    turn += 1
