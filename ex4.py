ordered_list = [1, 3, 5, 30, 42, 43, 500]
num = int(input("Enter a number: "))

def find_number(lst, target):
    if target in lst:
        message = f"{target} is in the list."
    else:
        message = f"{target} is not in the list."
    print(message)
    return message

find_number(ordered_list, num)
