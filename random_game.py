import random
user_points=0
system_points=0

rounds=3
while rounds>0:
    system=random.randint(1,100)
    user=int(input("enter your guess  number"))
    print(f"system number {system}")

    if system==user:
       user_points+=2
       print(f"correct guess!\n you got 2 points")
    else:
        system_points+=2
        print(f"oops!\n guess is not correct !")
    rounds-=1
print(f"user got{user_points} points")
print(f"system got {system_points}points")
if user_points > system_points:
    print(f"user  win with  game with {user_points}points")
else:
    print(f"system win the game {system_points}points")

