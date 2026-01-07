def process_payment(amount):
    if amount <= 0:
        return "Invalid amount"

    if amount <= 1000:
        return "Payment approved"
    else:
        return "Payment requires verification"

if __name__ == "__main__":
    amt = float(input("Enter payment amount: "))
    result = process_payment(amt)
    print(result)
