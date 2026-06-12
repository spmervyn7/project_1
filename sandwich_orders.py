sandwich_orders = ['tuna', 'turkey', 'ham', 'beef', 'chicken', 'caprese',
            'veggie', 'pastrami', 'BLT', 'panini', 'grilled cheese', 'bánh mì',
            'cheesesteak', 'breakfast', 'reuben', 'cuban', 'club', 'submarine' ]
finished_sandwiches = []

for sandwich in sandwich_orders:
    finished_sandwiches.append(sandwich)
    print(f"I made your {sandwich} sandwich.")

print("\nThe following sandwiches have been made:")
for sandwich in finished_sandwiches:
    print(f"{sandwich} sandwich")