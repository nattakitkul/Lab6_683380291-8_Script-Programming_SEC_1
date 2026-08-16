def check_sign(num):
    if num > 0:
        return "Positive"
    elif num < 0:
        return "Negative"
    else:
        return "Zero"


def check_even_odd(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"


num = int(input("Enter a number: "))

print(check_sign(num))
print(check_even_odd(num))