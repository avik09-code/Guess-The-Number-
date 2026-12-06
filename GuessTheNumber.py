import random  
def main():
    num = random.randint(1,100)    #Picks Random number b/w 1-100
    while True:
        guess=int(input("Enter the guess (1-100):-"))
        if guess < 1 or guess >100:
            print("Invalid number")
            continue
        if guess > num:
            print("Try Lower")
        elif guess < num:
            print("Try Higher")
        else:
            print("Correct!!")
            break
            
def user_confirmation():
    while True:
        confirmation=input("Want to play more (yes/no):-").lower().capitalize() 
        if confirmation== "Yes":
            print("Lets goo")
            main()
        elif confirmation == "No":
            print("BYE!!")
            break
        else:
            print("Please answer in yes or no")
            continue

main()
user_confirmation()



