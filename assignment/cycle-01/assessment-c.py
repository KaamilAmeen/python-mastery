# Q1. Personal information system
# name = input("Enter your name: ")
# age = int(input("Enter your age: "))
# city = input("Enter your city: ")
# profession = input("Enter your profession: ")

# print("Personal information system")
# print(name)
# print(age)
# print(city)
# print(profession)

# Q2. Electricity bill calculator
# elec_consumption = int(input("Enter electricity consumption units: "))


# def Electricity_bill_calculator(units):
#     amount = 0

#     if units > 250:
#         amount += (units - 250) * 7.5
#         units = 250

#     if units > 100:
#         amount += (units - 100) * 5
#         units = 100

#     if units > 0:
#         amount += units * 3

#     return amount


# result = Electricity_bill_calculator(elec_consumption)

# print(f"The bill is {result} rupees")

# Q3. Number classification

# num = int(input("Enter a Number: "))


# def check_pos_neg_zero(n):
#     result = ""
#     if (n > 0):
#         result = "Positive"
#     elif (n < 0):
#         result = "Negative"
#     else:
#         result = "Zero"
#     return result


# def check_even_or_odd(n):
#     result = ""
#     if (n % 2 == 0):
#         result = "Even"
#     else:
#         result = "Odd"
#     return result


# pos_neg_zero = check_pos_neg_zero(num)
# even_or_odd = check_even_or_odd(num)

# print(f"The number is {pos_neg_zero}")
# print(f"The number is {even_or_odd}")

# Q4. Multiplication table generator
# n = int(input("Choose a table: "))
# for i in range(1, 21):
#     print(f"{n} X {i} = {n*i}")

# Q5. Palindrome number checker
# num = int(input("Choose a Number: "))


# def reverse_number(n):
#     reversed_num = 0
#     if (n >= 0):
#         while (n > 0):
#             last_digit = n % 10
#             reversed_num = reversed_num * 10 + last_digit
#             n = n // 10
#         return reversed_num


# reversed_num_result = reverse_number(num)


# def check_palindrome(n, reversed_num):
#     if n >= 0:
#         if (n == reversed_num):
#             print("This number is a palindrome")
#         else:
#             print("It is not a palindrome")

#     else:
#         print("Cant check negative numbers")


# palindrome_result = check_palindrome(num, reversed_num_result)


# Q6. Prime number range
# num1 = int(input("Enter a number 1: "))
# num2 = int(input("Enter a number 2: "))


# def check_prime_num_range(n1, n2):
#     if n1 > n2:
#         n1, n2 = n2, n1
#         print(f"Swapped range to check from {n1} to {n2}:\n")
#     for i in range(n1, n2+1):
#         if (i <= 1):
#             print(f"{i} is not a Prime Number")
#             continue

#         is_prime = True
#         for j in range(2, int(i ** 0.5) + 1):
#             if (i % j == 0):
#                 is_prime = False
#                 break

#         if (is_prime):
#             print(f"{i} is a prime number")
#         else:
#             print(f"{i} is a not prime number")


# check_prime_num_range(num1, num2)
# Q7. Armstrong number checker
# num = input("Enter a number: ")


# def check_armstrong_num(n):
#     num_str = str(n)
#     len_of_num = len(num_str)
#     result = 0
#     for i in num_str:
#         result += int(i) ** len_of_num

#     is_armstrong = False
#     if (result == int(num_str)):
#         is_armstrong = True
#     return is_armstrong


# result = check_armstrong_num(num)
# if (result):
#     print("It is an Armstrong number")
# else:
#     print("It is not an Armstrong number")

# Q8. Mini banking application
# amount_balance = 1000


# def check_balance(amount):
#     print(f"{amount} rupees is in this account")


# def deposit_money(amount_balance, depositing_amount):
#     amount_balance += depositing_amount
#     return amount_balance


# def withdraw_money(amount_balance, withdrawing_amount):
#     amount_balance -= withdrawing_amount
#     return amount_balance


# while True:
#     print("\n--- Transaction Menu ---")
#     print("1. Deposit")
#     print("2. Withdraw")
#     print("3. Check Balance")
#     print("4. Exit")

#     try:
#         choice = int(input("Enter a choice(options 1 - 4): "))
#     except ValueError:
#         print("Invalid input! Please enter a number.")
#         continue

#     if (choice == 1):
#         amount = int(input("Enter an amount: "))
#         if (amount > 0):
#             amount_balance = deposit_money(amount_balance, amount)
#             print(
#                 f"{amount} rupees deposited and the new balance is {amount_balance}")
#         else:
#             print("Invalid amount!")
#     elif (choice == 2):
#         amount = int(input("Enter an amount: "))
#         if (0 < amount <= amount_balance):
#             amount_balance = withdraw_money(amount_balance, amount)
#             print(f"{amount} is withdrawed and the new balance is {amount_balance}")
#         else:
#             print("Invalid amount!")
#     elif (choice == 3):
#         check_balance(amount_balance)

#     elif choice == 4:
#         print("Thank you! Exiting...")
#         break
#     else:
#         print("Invalid Choice!")
