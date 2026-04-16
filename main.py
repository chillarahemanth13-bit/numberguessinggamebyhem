import random
print("Welcome to the Number Guessing Game!")
print("1. easy(1-20) 2. medium(1-30) 3. hard(1-40)")
choice=int(input("Choose a difficulty level: "))
if choice==1:
    secret=random.randint(1,20)
    tries=5
elif choice==2:
    secret=random.randint(1,30)
    tries=8
elif choice==3:
    secret=random.randint(1,40)
    tries=10
else:
    print("invalid choice")
print("I have selected a secret number. Can you guess it?")    
guesses=[]
for i in range(tries):
    print("attempts left:", tries-i)
    guess=int(input("Enter your guess: "))
    if guess in guesses:
        print("You already guessed that number. Try again.")
        continue
    guesses.append(guess)
    if guess==secret:
        print("Congratulations! You guessed the number!")
        score=(tries-i)*10
        print("Your score is:", score)
        break
    diff=abs(secret-guess)
    if diff<=2:
        print("Very close!")
    elif diff<=5:
        print("Close!")
    elif guess<secret:
        print("Too low!")
    else:
        print("Too high!")
else:
    print("game over! The secret number was:", secret)        
