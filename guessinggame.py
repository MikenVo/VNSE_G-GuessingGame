# INSTRUCTIONS
# 1. INSTALL PYTHON (https://www.python.org/)
# 2. OPEN YOUR TERMINAL
# 3. TYPE "cd 'the directory you put the file'"
# 4. TYPE "python guessinggame.py"
# 5. IF YOU WANT TO PLAY AGAIN, DO STEP 4
# 6. HAVE FUN!!!


import random as rn

def main():
    rs = int(input("Type your start number: ").strip())
    re = int(input("Type your end numberr: ").strip())
    num = rn.randrange(rs, re)

    while True:
        n = int(input(f"Guess a number from {rs} to {re}: ").strip())

        if n == num and rs <= n <= re:
            print("Correct! Wanna play again? (Press R to play again, S to stop playing)")
            a = input().strip()
            if a == "R":
                main()
                break
            elif a == "S":
                print("See you later!")
                break
            else:
                print("Invalid")
                continue
        elif abs(n - num) == 1:
            print("Almost there!")
            continue
        else:
            print("Incorrect!")
            continue

main()