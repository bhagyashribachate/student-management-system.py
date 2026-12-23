# College Canteen Order Queue
# Name: bhagyashri bachate
# Roll No: 02

orders = []

n = int(input("Enter number of orders: "))

for i in range(n):
    order = input("Enter food order: ")

    if order.isdigite ():
    print ("invaild order!please enter food name")
    orders.append(order)

print("\nAll Orders:", orders)

if len(orders) > 0:
    completed = orders.pop(0)
    print("Completed Order:", completed)
else:
    print("No orders available.")

print("Remaining Orders:", orders)