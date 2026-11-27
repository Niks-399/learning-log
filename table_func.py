def print_table(number):
    for multiplier in range (1, 11):
        print(f"{number} x {multiplier} = {number * multiplier}")
number = int(input("Choose any number: "))

print_table(number)