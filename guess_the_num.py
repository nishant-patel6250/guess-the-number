def finder(attempts,num):
     while attempts>0:
        print(f"You have {attempts} attempts remaining to guess the number!")
        guess_num=int(input("Make a guess:"))
        if 1<=guess_num<=50:
            if guess_num<num:
                print("Your guess is low")
                attempts-=1
                if attempts==0:
                    print(f"You lose the game! The correct number is {num}")
            elif guess_num>num:
                print("Your guess is high")
                attempts-=1
                if attempts==0:
                    print(f"You lose the game! The correct number is {num}")    
            else:
                print(f"Your guess is right...the answer is {num}")
                attempts=0
        else:
            print("Number out of bounds")
            attempts-=1
            if attempts==0:
                    print(f"You lose the game! The correct number is {num}")
import random
import logo_art
print(logo_art.logo)
num=random.randint(1,50)
print("Let me think of a number between 1 to 50")
level=input("Choose a difficulty level....Type 'easy' or 'hard':")
if level=="easy":
    finder(attempts=10,num=num)
elif level=="hard":
    finder(attempts=5,num=num)
else:
    print("Invalid difficulty level selected!")

   
