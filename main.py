def total_cal(bill_amount, tip):
    amount = bill_amount*(1+0.01*tip)
    amount = round(amount,2)
    print(f"please pay ${amount}")
total_cal(200,15)
