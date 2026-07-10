import random

print("Welcome to Code Breaker Game")

secret_code = random.randrange(1000, 10000)

trials = 0

while True:
    
    try:

        user_guess = int(input("Enter four digit number as your guess: "))

        if user_guess < 1000 or user_guess > 9999:
            print("Enter a four digit number")
            continue
    
    except ValueError:
        print("Enter a valid number")
        continue

    result = ['X', 'X', 'X', 'X']

    secret_str = str(secret_code)
    guess_str =str(user_guess)

    if guess_str == secret_str:
        print("Great")
        print(f"The code is {secret_str}")
        break

    correct = 0
    for i in range(4):
        if guess_str[i] == secret_str[i]:
            result[i] = guess_str[i]
            correct += 1
        
    print(" ".join(result))

    print(f"You have {correct} correct digits")
    trials += 1

print(f"You took {trials} trials to guess the code")