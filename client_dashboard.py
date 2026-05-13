clients = [
    ["John Smith", 1500],
    ["Sara Jones", 800],
    ["Mike Brown", 2300],
    ["Lisa White", 450],
    ["Tom Davis", 3200],
    ["Marky Mark", 5000]
]
print("--- Client Accounts Dashboard ---")
print("")

for client in clients:
    name = client[0]
    balance = client[1]
    print("Client: " + name + " | Balance: $" + str(balance))
print('')
print('--- High Priority Clients ---')

for client in clients:
    name = client[0]
    balance = client[1]
    if balance > 1000:
        print(name + ' owes $' + str(balance) + ' - HIGH PRIORITY')
print('')
print("--- Summary ---")

total = 0
for client in clients:
    total = total + client[1]
    
print("Total owed: $" + str(total))
print("Total clients: " + str(len(clients)))