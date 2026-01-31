#REQUIRED MODULES :-NO MODULES REQUIRED 

from database import data

def save_data():
    with open("database.py", "w") as f:
        f.write(f"data = {data}")

print(f"BANK MANAGEMENT SYSTEM BY HAWABAAZI.COM")

logs= open("logs.txt" , "a")

while True:
    logs.write("\n \n") , logs.flush()
    access_or_create=input("Do you want to acess your account (A) or create a new account (N):-")
#-------------ACCESSING ACCOUNT------------------------------------------------------------#
    if access_or_create=="A":
        logs.write(f"\n account being acessed") ,logs.flush()
        account_number=input("Enter your Account Number:-")
        logs.write(f"\n account number entered as {account_number}") ,logs.flush()

        if account_number in data.keys():
            logs.write(f"\n account number {account_number} was found in database") , logs.flush()
            
            password=input("enter your password:")
            logs.write(f"\n password was entered as {"*"*len(password)}") , logs.flush()
            if password==data[account_number][0]:
                logs.write(f"\n entry successful") , logs.flush()
                print("entry succesful")
                print(f"balance={data[account_number][1]}")
                withdraw_or_deposit=input("do you want to withdraw or deposit money? (Y/N):-")
                #-------------------WITHDRAW/DEPOSIT----------------------------------
                if withdraw_or_deposit=="Y":
                    action=input("enter your action (W for withdraw and D for Deposit) :-")
                    #------------WITHDRAW-------------------------------------------

                    if action=="W":
                        logs.write(f"\n money is being withdrawn") , logs.flush()
                        withdrawal_amount=eval(input("enter amount to be withdrawn:-"))
                        logs.write(f"\n withdrawal amount: {withdrawal_amount}") , logs.flush()
                        if withdrawal_amount>data[account_number][1]:
                            print("not suffiecient funds")
                            logs.write(f"\n balance was insufficient") , logs.flush()

                        elif(withdrawal_amount<0):
                            print("invalid action")
                            logs.write(f"\n invalid amount({withdrawal_amount}) was entered") , logs.flush()

                        elif(withdrawal_amount<=data[account_number][1]):
                            data[account_number][1] -= withdrawal_amount
                            save_data()
                            print(f"withdrawal succesful , remaining balance={data[account_number][1]}")
                            logs.write(f"\n withdrawal of {withdrawal_amount} was successful") , logs.flush()

                    #--------------------DEPOSIT-------------------------------------------

                    elif action=="D":
                        logs.write(f"\n money is being deposited") , logs.flush()
                        deposit_amount=eval(input("enter amount deposited:-"))
                        logs.write(f"\n deposit amount: {deposit_amount}") , logs.flush()

                        if deposit_amount<=0:
                            print("enter a valid amount")
                            logs.write(f"\n invalid amount was being deposited ({deposit_amount})") , logs.flush()
                        
                        else:
                            data[account_number][1] +=deposit_amount
                            save_data()
                            print(f"deposition sucessful , final balance = {data[account_number][1]}")
                            logs.write(f"\n an amount of {deposit_amount} was deposited sucessfully") , logs.flush()

                        

        else:
            print("account not found in database. You should create an account")
            logs.write(f"\n the account number {account_number} was not found to be in the database.") , logs.flush()

#-------------CREATING ACCOUNT------------------------------#
    elif(access_or_create =="N" ):
        logs.write(f"\n a new account is being created") ,logs.flush()
        acc_num=input("enter account number :- ")
        logs.write(f"\n account number entered as {acc_num}") ,logs.flush()

        if acc_num in data.keys():
            logs.write(f"\n account number already exists") ,logs.flush()
            print("account already exists")

        else:
            name=input("enter your name :- ")
            logs.write(f"\n name entered as {name}") ,logs.flush()
            passw=input("enter your password :- ")
            logs.write(f"\n password entered as {"*"*len(passw)}") ,logs.flush()
            data.update({acc_num : [passw , 0 , name]})
            save_data()
            logs.write(f"\n new account under {name} created sucessfully with account number {acc_num}") ,logs.flush()