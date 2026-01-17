#rock paper & scissors game
name=input("Enter your name")
import random
game="Stone Paper Scissor"
print(f"Rules for the {game} game given below\n")
print(f"     CHOICES              WINNER     ")
print(f"Paper v/s Scissor ---- Scissor wins")
print(f"Paper v/s Rock    ---- Paper wins")
print(f"Scissor v/s Rock  ---- Rock wins")

while True:
    print(f"Enter your choice :\n 1).Rock\n2).Paper\n3).Scissor")

    user_choice=int(input(f"enter your choice {name}"))
    while user_choice>3 or user_choice<1:
        user_choice=int(input(print(f"{name} PLease enter valid choice")))
    
    #mapping user's choices i.e 1,2&3
    if user_choice==1:
        choice_entered="Rock"
    elif user_choice==2:
        choice_entered="Paper"
    else:
        choice_entered="Scissor"
    
    print("YOU CHOOSE : ",choice_entered)

     #FROM HERE ITS PROGRAM FOR COMP. RANDOMLY CHOOSING CHOICES
    print("COMPUTER's TURN")
    comp_choice=random.randint(1,3)   #random.randint is pre defined that generate random choice between no 1,2&3
    
    #mapping comp.'s choices i.e 1,2&3
    if comp_choice==1:
        comp_choice_entered="Rock"
    elif comp_choice==2:
        comp_choice_entered="Paper"
    else:
        comp_choice_entered="Scissor"

    print("COMPUTER CHOOSE :", comp_choice_entered)
    print(choice_entered,"v/s",comp_choice_entered)


    #logic for determining win lose or draw
    if user_choice==comp_choice:
        result="DRAW"
    elif (user_choice==1 and comp_choice==2) or (user_choice==2 and comp_choice==1):
        result=2 #if result = 2 then winner is person choosing 2 i.e paper
    elif (user_choice==1 and comp_choice==3) or (user_choice==3 and comp_choice==1):
        result=1  #if result = 1 then winner is person choosing 1 i.e rock
    elif (user_choice==2 and comp_choice==3) or (user_choice==3 and comp_choice==2):
        result=3  #if result = 3 then winner is person choosing 3 i.e scissor

    if result=="DRAW":
        print("<====IT's a TIE====>")
    elif result==user_choice:
        print("<====YOU WON====> ")
    else:
        print("<====COMPUTER WON====>")    

    #CHECK IF USER WANTS TO PLAY AGAIN
    print(f"{name} If you want to play again press 'Y')")
    print("If you want to quit game press any no.")
    answer=input().lower()#it takes user input ,if user typer in upper case lower() imediatly converts it into lowercase
    if answer=="y" :
        print("Let's start again")
    else:
        break

print("THANKS FOR PLAYING")