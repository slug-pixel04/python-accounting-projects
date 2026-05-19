clients = [
    {'name': 'John Smith', 'balance': 1500, 'overdue': True},
    {'name': 'Sara Jones', 'balance': 800, 'overdue': False},
    {'name': 'Mike Brown', 'balance': 2300, 'overdue': True},
    {'name': 'Lisa White', 'balance': 450, 'overdue': False},
    {'name': 'Tom Davis', 'balance': 3200, 'overdue': True}
]
print('---Client Recrod System---')
print('')

for client in clients:
    print('Client: ' + client['name'])
    print('Balance: $' + str(client['balance']))
    print('Overdue: ' + str(client['overdue']))
    print('')
print('---Overdue Clients---')
print('')

for client in clients:
    if client['overdue'] == True:
        print(client['name'] + " owes $" + str(client['balance']) + " and is OVERDUE")

print('')
total = 0
for client in clients:
    total = total + client['balance']
    
print('Total owed across all clients: $' + str(total))
print('total clients: ' + str(len(clients)))