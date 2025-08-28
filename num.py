import random
lowest_num=1
highest_num=100
answer=random.randint(lowest_num,highest_num)
guesses=0
is_running=True
print("Python Nummber Guessing Game")
print(f"Select a number between {lowest_num} and {highest_num}")
while is_running:
    guess=input("Enter your GUESS: ")
    if guess.isdigit():
        guess=int(guess)
        guesses +=1
       
        if guess<lowest_num or guess>highest_num: 
           print("That number is out of range")
           print(f"please select a number between {lowest_num} and {highest_num}") 
        elif guess<answer:
            print("too Low! try agian")
        elif guess>answer:
            print("too high! try again")   
        else:
            print(f"Correct! the answer was {answer}")
            print(f"Number of guesses: {guesses}")
            is_running==False
            print("the game was end")
        
    else:
        print("Invalid guess")
        print(f"Please select a number between {lowest_num} and {highest_num}")