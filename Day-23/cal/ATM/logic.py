data={
    123456:{"Pin":1234,"balance":5000,"transactions":[]},
    123457:{"Pin":1234,"balance":6000,"transactions":[]},
    123458:{"Pin":1234,"balance":7000,"transactions":[]},
    123459:{"Pin":1234,"balance":8000,"transactions":[]}
}

def login():
    global acc_num
    acc_num = int(input("Enter the account number: "))
    pin = int(input("Enter the pin: "))


    if acc_num in data and data[acc_num]["pin"] == pin:
        print("login Successful")
        return True
    else:
        print("Invalid login")
        return False

def menu():
    print()
    print('[C]heck Balance')
    print('[D]eposit')
    print('[w]ithdraw')
    print('[T]ransactions')
    print('C[h]ange Pin')
    print('[E]xit')

def checkbalance():
    print(f"Current Balance is {data[acc_num]['balance']}")

def deposit():
    amount = int(input("Enter the amount: "))
    data[acc_num]["balance"]+=amount
    data[acc_num]["transactions"].append(f'Deposit: ${amount}/')
    print(f"{amount} is deposited successfully")

def withdraw():
    amount = int(input("Enter the amount: "))
    if data[acc_num]["balance"]>= amount:
        data[acc_num]["balance"]>= amount
        data[acc_num]["transactions"].append(f'Withdraw: ${amount}/-')
        print(f"{amount} is withdraw succsessfully")
    else:
        print("Insuffiecent Balance")

def transactions():
    if data[acc_num]["transactions"]:
        print("------------Transactional History---------------")
        for i in data[acc_num]["transactions"]:
            print(i)
    else:
        print("No Transactions yet")

def changepin():
    pass





