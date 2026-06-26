import random

num = random.randint(1,100)
score = 0
guess = None

while guess != num:
    guess_number = int(input("Enter a number to guess between 1 and 100: "))
    score += 1
    
    if guess_number == num:
        print(f"Congrats You guessed it right and you have guessed it in {score} attempos : ")
        break
    elif guess_number>num:
        print("Guess smaller number than:", guess_number) 
    elif guess_number<num:
        print("Guess larger number than:", guess_number)    
