"""
Problem 1 - Paying Debt off in a Year
"""

def annualBalance(balance, annualInterestRate, monthlyPaymentRate):
    """
    Write a program to calculate the credit card balance after one year if a person only pays the minimum monthly payment required by the credit card company each month.
    balance - the outstanding balance on the credit card
    annualInterestRate - annual interest rate as a decimal
    monthlyPaymentRate - minimum monthly payment rate as a decimal
    """

    # Monthly interest rate = (Annual interest rate) / 12.0
    monthlyInterestRate = (annualInterestRate / 12.0)
    # print(monthlyInterestRate)

    # print("***")
    # print(balance)
    # print(annualInterestRate)
    # print(monthlyPaymentRate)
    # print("Remaining balance: ", (balance - (balance * monthlyPaymentRate) + (balance * monthlyInterestRate)))
    # print("***")
    
    # For each month, calculate statements on the monthly payment and remaining balance.
    # At the end of 12 months, print out the remaining balance.
    i = 1
    while i <= 12:
        # Monthly unpaid balance = (Previous balance) - (Minimum monthly payment)
        balance = (balance - (balance * monthlyPaymentRate))
        # Updated balance each month = (Monthly unpaid balance) + (Monthly interest rate x Monthly unpaid balance)
        balance = (balance + (balance * monthlyInterestRate))
        # print("Month", i, " Remaining balance: $", round(balance, 2))
        i += 1

    # Be sure to print out no more than two decimal digits of accuracy
    print("Remaining balance: ", (round(balance, 2)))

print(annualBalance(42, 0.2, 0.04))