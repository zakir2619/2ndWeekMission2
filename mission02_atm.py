balance = 25000
pin = 1234
attempts = 0
max_attempts = 3
logged_in = False
while attempts < max_attempts:
    password = int(input("Enter a valid password:  "))
    if password == pin:
        print("Login successful!")
        logged_in = True
        break
    else:
        attempts = attempts + 1
        if attempts < max_attempts:
            print("Wrong password.")
if not logged_in:
    print("You have exceeded the maximum number of attempts.")
else:        
    while True:
        asking_amount = int(input("Enter a valid amount: "))
        if asking_amount <= 0:
            print("Please enter a valid amount.")
        elif asking_amount > balance:
            print("Insufficient funds.")
        elif asking_amount > 20000:
            print("Maximum withdrawal limit is 20000.")
        elif asking_amount%500 != 0:
            print("Only multiples of 500.")
        else:
            balance = balance - asking_amount
            notes_1000 = asking_amount // 1000
            remaining_amount = asking_amount % 1000
            notes_500 = remaining_amount // 500
            print(f"Withdrawal successful! You have withdrawn {asking_amount}.")
            print(f"1000 x {notes_1000}")
            print(f"500 x {notes_500}")
            print(f"Remaining balance: {balance}")
        
        if balance == 0:
            print("Your account balance is 0. Session ended.")
            break
        more_money = input("Any more transactions? if yes type Y if no type N ").strip().upper()
        if more_money != "Y":
            print(f"Transaction completed. Your balance is {balance}.")
            break

