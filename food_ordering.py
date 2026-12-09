italian_food = ["Pasta Bolognese", "Pepperoni pizza", "Margherita pizza", "Lasagna"]
def find_meal(name, menu):
  if name in menu:
    return name
  else:
    return None
def select_meal(name):
  return find_meal(name, italian_food)
def display_available_meals():
  print("Available Italian Meals:")
  for name in italian_food:
    print(name)
def create_summary(name, amount):
  order = select_meal(name)
  if order:
    return(f"You ordered {amount} {order}")
  else:
    return("Meal not found")
print("Welcome to the Food Order System!")
display_available_meals()
name_input = input("What are you ordering?: ")
amount_input = input("How many are you ordering?: ")
result = create_summary(name_input, amount_input)
print(result)
