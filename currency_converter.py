# Currency Converter

print("===== Currency Converter =====")

rupees = float(input("Enter Amount in INR: ₹"))

print("\n1. USD")
print("2. EUR")
print("3. GBP")

choice = input("Choose Currency (1-3): ")

if choice == "1":
    usd = rupees / 86
    print("Amount in USD: $", round(usd, 2))

elif choice == "2":
    eur = rupees / 100
    print("Amount in EUR: €", round(eur, 2))

elif choice == "3":
    gbp = rupees / 116
    print("Amount in GBP: £", round(gbp, 2))

else:
    print("Invalid Choice")