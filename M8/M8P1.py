principal = float(input("Enter principal amount: "))
rate = float(input("Enter interest rate: "))

total_interest = 0

print()
print("Year".ljust(8) + "Beginning".rjust(12) + "Ending".rjust(14))
print("".ljust(8) + "Balance".rjust(12) + "Balance".rjust(14))

for year in range(1, 6):
    interest = principal * rate
    ending = principal + interest

    beginning_text = f"${principal:,.2f}"
    ending_text = f"${ending:,.2f}"
    print(str(year).ljust(8) + beginning_text.rjust(12) + ending_text.rjust(14))

    total_interest = total_interest + interest
    principal = ending

print()
print(f"Total interest earned: ${total_interest:,.2f}")
