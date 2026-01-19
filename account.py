def account_details(balance,deposit,withdraw):
    return balance+deposit-withdraw
if __name__=="__main__":
    balance=1000
    deposit=200
    withdraw=100
    final_balance=account_details(balance,deposit,withdraw)
    print("finalbalance",final_balance)
