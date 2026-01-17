# relation_game.py

# check your relation
import random
p1=input("enter your name : ")
p2=input("enter name of your partner : ")


questions = [
["what is your favorite food of your partner"],
["what is your favorite movie of your partner"],
["who is the person your partner like most other than you "],
["how many siblings does your patner have"],
["In which you both met first time"]
]


random.shuffle(questions)

#p1 gives real ans
p1ans=[]
print(f"{p1} give the answers of the following questions")
for q in questions:
    ans=input(f"{q}\n your answer : ")
    p1ans.append(ans.strip().lower())

#p2 gives real ans

p2ans=[]
print(f"{p2} lets check your relation with {p1}\n Give answer of the following ques. about {p1}")
for q in questions:
    ans=input(f"{q}\n your answer : ")
    p2ans.append(ans.strip().lower())

#comparing answers of p1 and p2
level=[1,2,3,4,5]
points=0

for i in range (0,5):
    print(f"{i+1}:{questions[i]}")
    print(f"your answer : {p1ans[i]}")
    print(f"real answer : {p2ans[i]}")

    if p1ans[i] == p2ans[i]:
        print("✅ Correct ans!")
        if i <= 2:
            points += 100
        else:
            points += 200
    else:
        print("❌ Wrong guess.")

    
  

if points == 0:
    print(f"💔 {points} points ! Looks like {p1} & {p2} you both need to understand each other better.")
elif points <= 300:
    print(f"🙂 {points} points ! {p1} & {p2} You share a decent bond, but spend more time together.")
elif points <= 600:
    print(f"😍 {points} points ! Strong bond! {p1} & {p2} You both know each other well.")
else:
    print(f"💞 {points} points ! Perfect couple! {p1} & {p2} You are made for each other.")