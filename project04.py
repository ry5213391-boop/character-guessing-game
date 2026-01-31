import random
gen_char = random.choice("abcdefghijklmnopqrstuvwxyz")
attempt = 0
print("Welcome to Character Guessing Game!!!\n")
print("I have selected a lowercase alphabet from a to z.\n")
while True:
    try:
        guess = input("Enter alphabet between a to z: ").strip().lower()
        attempt += 1
        
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only ONE alphabet between a to z.")
            continue
        
        if guess < gen_char:
            print("Too early -> Try a later alphabet.")
        elif guess > gen_char:
            print("Too late -> Try a earlier alphabet.")
        else:
            print(f" Correct! You guessed it in {attempt} attempts.")
            break
    
    except Exception:
        print("Something went wrong. Try Again!!")
print("Thank you for playing Character Guessing Game. See you Again!!!")
    
