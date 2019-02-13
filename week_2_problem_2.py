"""
Problem 2 - Paying Debt Off in a Year
"""

def annualBalance(balance, annualInterestRate):
    """
    Write a program that calculates the minimum fixed monthly payment needed in order pay off a credit card balance within 12 months. By a fixed monthly payment, we mean a single number which does not change each month, but instead is a constant amount that will be paid each month.
    balance - the outstanding balance on the credit card
    annualInterestRate - annual interest rate as a decimal
    """

    # Monthly interest rate = (Annual interest rate) / 12.0
    monthlyInterestRate = (annualInterestRate / 12.0)

    # For each month, calculate statements on the monthly payment and remaining balance.
    # At the end of 12 months, print out the remaining balance.
    payment = 10
    remainingBalance = balance
    #while remainingBalance >= 0:

    while remainingBalance >= 0:   
        i = 1
        while i <= 12:
            # Monthly unpaid balance = (Previous balance) - (Minimum monthly payment)
            remainingBalance = (remainingBalance - payment)
            # Monthly unpaid balance = (Previous balance) - (Minimum fixed monthly payment)
            remainingBalance = (remainingBalance + (remainingBalance * monthlyInterestRate))
            print("Month", i, " Remaining balance: $", round(remainingBalance, 2))
            i += 1
        payment += 10
        remainingBalance == balance
    else:
        # Be sure to print out no more than two decimal digits of accuracy
        print("Lowest payment: ", (round(payment, 2)))

print(annualBalance(4773, 0.2))