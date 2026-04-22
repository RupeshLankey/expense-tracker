import tkinter as tk

root = tk.Tk()
root.title("Expense Tracker")
items = []

# Item Name
tk.Label(root, text="Item Name").pack()
entry_name = tk.Entry(root)
entry_name.pack()

# Cost
tk.Label(root, text="Cost").pack()
entry_cost = tk.Entry(root)
entry_cost.pack()

# Users
tk.Label(root, text="Users (comma separated)").pack()
entry_users = tk.Entry(root)
entry_users.pack()

# Paid By
tk.Label(root, text="Paid By").pack()
entry_paid = tk.Entry(root)
entry_paid.pack()

def add_item():
    item_name = entry_name.get()
    cost = float(entry_cost.get())
    users = [name.strip().lower() for name in entry_users.get().split(",")]
    paid_by = entry_paid.get().strip().lower()



    item = {
        "name": item_name,
        "cost": cost,
        "users": users,
        "paid_by": paid_by
    }

    items.append(item)
    result_text.insert("end", f"Added: {item_name} (${cost})\n")

    print("Item added:", item)  # debug

    # clear inputs
    entry_name.delete(0, 'end')
    entry_cost.delete(0, 'end')
    entry_users.delete(0, 'end')
    entry_paid.delete(0, 'end')




def calculate():
    print("Calculate clicked")
    print("Items:", items)

    owes = {}
    paid = {}

    for item in items:
        split_cost = item["cost"] / len(item["users"])

        for user in item["users"]:
            owes[user] = owes.get(user, 0) + split_cost

        payer = item["paid_by"]
        paid[payer] = paid.get(payer, 0) + item["cost"]

    net = {}
    all_people = set(list(owes.keys()) + list(paid.keys()))

    result_text.delete("1.0", "end")

    for person in all_people:
        amount = paid.get(person, 0) - owes.get(person, 0)

        if amount > 0:
            result_text.insert("end", f"{person} should receive: {amount:.2f}\n")
        elif amount < 0:
            result_text.insert("end", f"{person} should pay: {abs(amount):.2f}\n")
        else:
            result_text.insert("end", f"{person} is settled\n")

tk.Button(root, text="Add Item", command=add_item).pack()
tk.Button(root, text="Calculate", command=calculate).pack()

result_text = tk.Text(root, height=10, width=30)
result_text.pack()


root.mainloop()