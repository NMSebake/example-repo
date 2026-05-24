import math

# This block prints out the finance calculator options for the users
cal_options = '''
What would you like to calculate?
      
Investment - to calculate the amount of interest you'll earn on your investment.
      
Bond - to calculate the amount you'll have to pay on a home loan.
'''
print(cal_options)


# This block requests the users to choose between finance calculators 
while True:
    cal_choice = input('Enter either "investment" or "bond" from the menu above to proceed: ').upper()

    if cal_choice == "INVESTMENT" or cal_choice == "BOND": 
        print("\nUnderstood\n")
        break

    else:
        print('\nPlease enter either "investment" or "bond"\n')

# This block requests the investment details and calculates accordingly
# Input validation using try-except inspired by: https://www.geeksforgeeks.org/python-try-except/

if cal_choice == "INVESTMENT":
    while True:
        try:
            principal = float(input("Please enter the amount you are depositing: "))
            if principal <= 0:
                print("Deposit amount needs to be above 0.")
                continue

            int_rate = float(input("Please enter the interest rate (without the percentage sign): ")) / 100
            if int_rate <= 0:
                print("Interest rate needs to be above 0.")
                continue
   
            invest_duration = float(input("What is the duration of your investment(in years)? "))
            if invest_duration <= 0:
                print("Investment duration needs to be above 0.")
                continue

            break
        except ValueError:
            print("\nThat is an invalid input. Try again and only enter numbers.\n")

    while True:
        interest = input("Do you want 'simple' or 'compound' interest? Enter either 'simple' or 'compound': ").upper()

        if interest == "SIMPLE" or interest == "COMPOUND":
            print("Understood\n")
            break
        else:
            print("\n Please enter either 'simple' or 'compound'.")

    # This block calculates the simple and compounded interest
    if interest == "SIMPLE":
        simple_int = principal * (1 + int_rate * invest_duration)
        simple_int_earned = simple_int - principal
        print(f"Using simple interest, the total amount after {invest_duration} year/s is {simple_int:,.2f}. Interest earned amounts to {simple_int_earned:,.2f}.")

    elif interest == "COMPOUND":
        compound_int = principal * (math.pow((1 + int_rate),invest_duration))
        compound_int_earned = compound_int - principal
        print(f"Using compound interest, the total amount after {invest_duration} year/s is {compound_int:,.2f}. Interest earned amounts to {compound_int_earned:,.2f}.")

# This block requests the Bond details if the user selected to use the Bond calculator and calculates the bond repayment
if cal_choice == "BOND":
    while True:
        try:
            present_value = float(input("What is the present value of your bond?: "))
            if present_value <= 0:
                print("The value of your bond needs to be above 0.")
                continue

            bond_int_rate = float(input("What is the annual interest rate on your bond(without the percentage sign)?: "))
            if bond_int_rate <= 0:
                print("The value of your interest rate needs to be above 0.")
                continue
            
            while True:
                try:
                    repayment_time = int(input("How long are you going to pay the bond(in months)?: "))
                    if repayment_time <= 0:
                        print("The duration of your bond needs to be above 0.")
                        continue
                    break
                except ValueError:
                    print("You need to enter whole numbers for months.")


            break

        except ValueError:
            print("\nThat is an invalid input. Try again and only enter numbers.\n")

    bond_int_rate = bond_int_rate / 100
    monthly_int_rate = bond_int_rate / 12
    
    # This block calculates the Bond Repayment
    bond_repayment = (monthly_int_rate * present_value) / (1 - (1 + monthly_int_rate) ** (-repayment_time))
    print(f"Your monthly bond repayment is {bond_repayment:,.2f} per month")