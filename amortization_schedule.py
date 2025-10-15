def amortization_schedule(principal, annual_rate, years, total_payments):
    global payment, per_interest_rate
    per_interest_rate = (annual_rate / 100) / (total_payments / years)
    payment = principal * (per_interest_rate * (1 + per_interest_rate)**total_payments) / ((1 + per_interest_rate)**total_payments - 1)

    balance = principal
    print(f'{"No":>3} {"Payment":>12} {"Interest":>12} {"Principal":>12} {"Balance":>12}')
    
    for i in range(1, total_payments+1):
        interest = balance * per_interest_rate
        principal_payment = payment - interest
        balance -= principal_payment

        if balance < 0:
            balance = 0
        
        print(f'{i:>3} {payment:>12.2f} {interest:>12.2f} {principal_payment:>12.2f} {balance:>12.2f}')

if __name__ == "__main__":
    try:
        principal = float(input("Loan amount: "))
        annual_rate = float(input("Annual interest rate (in %): "))
        years = float(input("Loan period (in years): "))
        total_payments = int(input("Number of Payments: "))

        amortization_schedule(principal, annual_rate, years, total_payments)

        print('-'*50)
        print("Amortization schedule completed.")
        print(f'Requested Loan Amount: {principal:,.2f}')
        print(f'Annual Interest Rate: {annual_rate}%')
        print(f'Loan Period (in years): {years}')
        print(f'Number of Payments: {total_payments}')
        print(f'Interest Rate per Payment: {per_interest_rate*100:.4f}%')
        print(f'Payment per Period: {payment:,.2f}')
        print(f'Total Repayment: {payment * total_payments:,.2f}')
        print(f'Total Interest Paid: {(payment * total_payments) - principal:,.2f}')
        
    except ValueError:
        print("Please enter numbers only")