#Student name:Jordan Cabrera
#Course number:cmp131
#Week number:09
#Lab number:1
#Assignment title:futuer value
def futureValue(present,rate,months):
    future=present*(1+rate)**months
    return future
def main():
        print("Future Value Calculator")
        present=float(input("Enter present value: $"))
        rate=float(input("Enter monthly intrest rate:"))
        months=int(input("Enter numbers of months:"))
        if present<0 or rate<0 or months<0:
            print("Error: Invalid input.")
        else:
            decimalRate=rate/100
            future = futureValue(present,decimalRate, months)
            print("Account Summary")
            print(f"Present Value: ${present:.2f}")
            print(f"Monthly Interest Rate: {rate}%")
            print("Number of Months:", months)
            print(f"Future Value: ${future:.2f}")
main()