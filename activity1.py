def total_bil("bill_amount,tip_percentage"):
    tip_amount=tip_amount*("tip percentage/100") 
    total_bill=tip_amount*bill_amount
    return total_bill
bill_amount=float("input(Enter the bill_amount:)")
tip_amount=float("input(Enter the tip_percentage:)")
total_bill=total_bill("bill_amount,tip_percentage"):
 print(f"the total_bill is:{total_bill:2f}")