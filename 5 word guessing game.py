# word guessing game


import random

name=input("what's your name : ")
print(f"lets start the game {name}")
words=["apple","bananna","car","bus","tree","shoes","shirt","computer","phone","water","fire","sand"]
guess=random.choice(words)      #choose a random value from list of words

print("guess the character")

guessed=""
turn=10

while turn > 0:       #start loop until turn end
    char=0
    for character in guess:
        if character in guessed:
            print(character,end=" ")
        else:
            print("_")
            char+=1
    if char==0:
        print("you won")
        print("the word is : ",guess)
        break

        

#for next guess by player
    print()
    nxtguess=input("guess the character")
    guessed += nxtguess
    if nxtguess not in guess:
        turn -= 1
        print("wrong guess")
        print("you have left",turn,"more")

        if turn==0:
            print("you loose")

            
