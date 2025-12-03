import random

class Bank:
    Holder_Details = []

    def create_new_Account(self):
        print("===*** Welcome to Union Bank *===")

        new_Holder = {}

        new_Holder['Holder_Name'] = input('Enter Holder name: ')
        new_Holder['Aadhar_Number'] = input('Enter Aadhar number: ')
        new_Holder['Mobile'] = input('Enter Mobile number: ')
        new_Holder['IFSCCODE'] = 'IFSC05235'
        
        # Generate account number
        data = random.randint(1111111111, 9999999999)
        new_Holder['Account_Number'] = data

        # Choose account type
        Type_of_Acc = input('Select Account Type (Saving / Zero): ').lower()

        while True:
            if Type_of_Acc == 'saving':
                print("Your Account is Saving. You must deposit 500 rupees.")
                s_acc = int(input("Deposit 500 rupees: "))

                if s_acc == 500:
                    new_Holder['Sufficient_Balance'] = s_acc
                    break
                else:
                    print('Please deposit exactly 500 rupees.')

            elif Type_of_Acc == 'zero':
                print("Your Account is Zero Balance. You must deposit 100 rupees.")
                s_acc = int(input("Deposit 100 rupees: "))

                if s_acc == 100:
                    new_Holder['Sufficient_Balance'] = s_acc
                    break
                else:
                    print('Please deposit exactly 100 rupees.')

            else:
                print("Invalid type. Choose Saving or Zero.")
                Type_of_Acc = input('Select Account Type (Saving / Zero): ').lower()

        Bank.Holder_Details.append(new_Holder)
        print("\nAccount Successfully Created!")
        print(new_Holder)

    # ==================== Deposit ======================

    def Deposit(self):
        print('====== Welcome to Deposit Option ======')

        n1 = input('Enter Holder Name: ')
        n2 = int(input('Enter Account Number: '))
        n3 = int(input('Enter Deposit Amount: '))

        for x in Bank.Holder_Details:
            if x["Holder_Name"] == n1 and x["Account_Number"] == n2:
                x["Sufficient_Balance"] += n3
                print("Amount Deposited Successfully!")
                print("Updated Balance:", x["Sufficient_Balance"])
                return
        
        print("❌ Account not found.")

    # ==================== Withdraw ======================

    def Withdraw(self):
        print('====== Welcome to Withdraw Option ======')

        p1 = input('Enter Holder Name: ')
        p2 = int(input('Enter Account Number: '))
        p3 = int(input('Enter Amount to Withdraw: '))

        for x in Bank.Holder_Details:
            if x["Holder_Name"] == p1 and x["Account_Number"] == p2:
                
                if x["Sufficient_Balance"] >= p3:
                    x["Sufficient_Balance"] -= p3
                    print(f"Withdrawal successful. Remaining Balance: {x['Sufficient_Balance']}")
                    return
                else:
                    print("❌ Insufficient balance.")
                    return

        print("❌ Account not found.")

    # ==================== Account Details ======================

    def Details(self):
        t1 = input('Enter Holder name: ')
        t2 = int(input('Enter Account Number: '))

        for x in Bank.Holder_Details:
            if x['Holder_Name'] == t1 and x['Account_Number'] == t2:
                print("\n--- Account Details ---")
                for a, b in x.items():
                    print(a, "==>", b)
                return
        
        print("❌ No matching record found.")

    # ==================== Check Balance ======================

    def Check_Balance(self):
        t10 = input('Enter Holder name: ')
        t20 = int(input('Enter Account Number: '))

        for x in Bank.Holder_Details:
            if x['Holder_Name'] == t10 and x['Account_Number'] == t20:
                print("Balance ==> ", x['Sufficient_Balance'])
                return
        
        print("❌ No matching record found.")


# Create object
obj = Bank()

# ==================== MENU =========================
while True:
    print('''
----- Bank Menu -----
1) Create New Account
2) Deposit
3) Withdraw
4) Account Details
5) Check Balance
6) Exit
''')

    choice = input("Choose an option (1-6): ")

    if choice == '1':
        obj.create_new_Account()
    elif choice == '2':
        obj.Deposit()
    elif choice == '3':
        obj.Withdraw()
    elif choice == '4':
        obj.Details()
    elif choice == '5':
        obj.Check_Balance()
    elif choice == '6':
        print("Thank you for using the banking system.")
        break
    else:
        print("Invalid option. Please choose between 1 to 6.")



                                # THE END