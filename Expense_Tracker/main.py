# quantity = int(input("Enter quantity: "))

# expense=[]

# total_expense = float(input("Enter total expense: "))
# category = input("Enter category: ")
# person_name = input("Enter name: ").split(",")

# per_person = total_expense / len(person_name)
# print(per_person)

# expenses = []

# total_expense = float(input("Enter total expense: "))
# category = input("Enter category: ")
# number_of_persons = int(input("Enter number: "))

# person_name = [input("Enter names: ").split(",")]

# if len(person_name) == 0:
#     print("No users entered!")
# else:
#     per_person = total_expense / len(person_name)

#     print("Each person should pay:", per_person)



# items = [] #created this list to store the data of items 

# num_items = int(input("Enter number of items: "))

# for i in range(num_items):
#     print(f"Item {i+1}")

#     item_name = input("Enter item name: ")
#     cost = float(input("Enter cost: "))
#     users = [name.strip() for name in input("Enter users: ").split(",")]

#     item = {
#         "name": item_name,
#         "cost": cost,
#         "users": users
#     }
#     items.append(item) 

# balances = {}

# for item in items:
#     split_cost = item["cost"] / len(item["users"])

#     for user in item["users"]:
#         balances[user] = balances.get(user, 0) + split_cost
       

# print("Final balances:")

# for person, amount in balances.items():  #this changed person,amount into key value pairs
#     print(f"{person} should pay: {amount:.2f}")



items = [] #created this list to store the data of items 

# num_items = int(input("Enter number of items: "))

# for i in range(num_items):
#     print(f"Item {i+1}")

#     item_name = input("Enter item name: ")
#     cost = float(input("Enter cost: "))
#     users = [name.strip() for name in input("Enter users: ").split(",")]
#     paid_by=input("Who paid:").strip()

#     item = {
#         "name": item_name,
#         "cost": cost,
#         "users": users,
#         "paid_by": paid_by
#     }
#     items.append(item) 
def calculate_settlement(items):
    owes = {}
    paid = {}

    for item in items:
        split_cost = item["cost"] / len(item["users"])

    for user in item["users"]:
        owes[user] = owes.get(user, 0) + split_cost

    payer = item["paid_by"]
    paid[payer] = paid.get(payer, 0) + item["cost"]

net = {}

all_people = set(list(owes.keys()) + list(paid.keys()))  #list is used to combine the keys, coz we cant directly combine the dict keys as it gives error and we are using .keys from dict and changing them to set to remove duplicate keys

for person in all_people:
    net[person] = paid.get(person, 0) - owes.get(person, 0)

# Separate people into creditors and debtors
creditors = []
debtors = []

for person, amount in net.items():
    if amount > 0:
        creditors.append([person, amount])   # person should receive
    elif amount < 0:
        debtors.append([person, -amount])    # convert to positive, person should pay

# print("Settlement:")
transactions = []
i = 0
j = 0

while i < len(debtors) and j < len(creditors):
    debtor_name, debt_amount = debtors[i]
    creditor_name, credit_amount = creditors[j]

    payment = round(min(debt_amount, credit_amount), 2)

    if payment > 0:
        print(f"{debtor_name} pays {creditor_name}: {payment:.2f}")

    debtors[i][1] -= payment
    creditors[j][1] -= payment

    if debtors[i][1] <= 0:
        i += 1

    if creditors[j][1] <= 0:
        j += 1

# print("Final balances:")

# for person, amount in net.items():
#     if amount > 0:
#         print(f"{person} should receive: {amount:.2f}")
#     elif amount < 0:
#         print(f"{person} should pay: {abs(amount):.2f}")
#     else:
#         print(f"{person} is settled")
