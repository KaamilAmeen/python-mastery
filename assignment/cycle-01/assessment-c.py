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


# def Electricity_bill_calculator(elec_consumption):
#     amount = 0

#     if (elec_consumption <= 100):
#         amount = elec_consumption * 3
#     elif (elec_consumption <= 250):
#         amount = elec_consumption * 5
#     else:
#         amount = elec_consumption * 7.5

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
