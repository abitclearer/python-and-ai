# A set of strings can print in a different order each run: the video shows one real run.
football = {"Ava", "Ben", "Daniel", "Finn", "Henry", "Jack", "Leo"}
basketball = {"Ben", "Daniel", "Finn", "Grace", "Mia"}
french = {"Chloe", "Daniel", "Emma", "Finn", "Isla", "Mia"}
art = {"Chloe", "Daniel", "Finn", "Grace", "Henry", "Isla"}

# 1. Both French and art
both = french.intersection(art)
print(f"French and art: {both}")
both2 = french & art
print(f"French and art: {both2}")

# 2. All four clubs
all_four = football & basketball & french & art
print(f"All four clubs: {all_four}")

# 3. Football, but not basketball
only_football = football.difference(basketball)
only_football2 = football - basketball
only_football3 = {s for s in football if s not in basketball}
print(f"Football, not basketball: {only_football}")
print(f"Football, not basketball: {only_football2}")
print(f"Football, not basketball: {only_football3}")

# 4. How many clubs is each student in?
all_students = football | basketball | french | art
print(all_students)
all_list = [*football, *basketball, *french, *art]
for s in all_students:
    print(f"{s}: {all_list.count(s)}")

# Output:
# French and art: {'Finn', 'Daniel', 'Chloe', 'Isla'}
# French and art: {'Finn', 'Daniel', 'Chloe', 'Isla'}
# All four clubs: {'Finn', 'Daniel'}
# Football, not basketball: {'Jack', 'Henry', 'Leo', 'Ava'}
# Football, not basketball: {'Jack', 'Henry', 'Leo', 'Ava'}
# Football, not basketball: {'Jack', 'Henry', 'Leo', 'Ava'}
# {'Grace', 'Finn', 'Ben', 'Ava', 'Chloe', 'Mia', 'Emma', 'Leo', 'Jack', 'Daniel', 'Isla', 'Henry'}
# Grace: 2
# Finn: 4
# Ben: 2
# Ava: 1
# Chloe: 2
# Mia: 2
# Emma: 1
# Leo: 1
# Jack: 1
# Daniel: 4
# Isla: 2
# Henry: 2
