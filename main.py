MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

profit = 0.0

def is_resource_sufficient(order_ingredients):
    """Returns True if resources are sufficient, else False with message."""
    for item, amount_required in order_ingredients.items():
        if amount_required > resources.get(item, 0):
            print(f"Sorry, there is not enough {item}.")
            return False
    return True

def process_coins():
    """Returns the total calculated from coins inserted."""
    print("Please insert coins.")
    quarters = int(input("How many quarters? ($0.25): ")) * 0.25
    dimes = int(input("How many dimes? ($0.10): ")) * 0.10
    nickels = int(input("How many nickels? ($0.05): ")) * 0.05
    pennies = int(input("How many pennies? ($0.01): ")) * 0.01
    total = quarters + dimes + nickels + pennies
    return total

def is_transaction_successful(payment, cost):
    """Return True if payment is sufficient, else False. Handles change and profit."""
    global profit
    if payment < cost:
        print("Sorry that's not enough money. Money refunded.")
        return False
    elif payment > cost:
        change = round(payment - cost, 2)
        print(f"Here is ${change} in change.")
        profit += cost
        return True
    else:
        profit += cost
        return True
    
def make_coffee(drink_name, order_ingredients):
    """Deduct the required ingredients from the resources."""
    for item, amount_required in order_ingredients.items():
        resources[item] -= amount_required
    print(f"Resources after making {drink_name}: {resources}")
    print(f"Here is your {drink_name} ☕. Enjoy!")


def coffee_machine():
    """Main loop for the coffee machine."""
    is_on = True

    while is_on:
        choice = input("What would you like? (espresso/latte/cappuccino): ").lower()

        if choice == "off":
            # secret code to turn machine off
            print("Turning off... Goodbye!")
            is_on = False
        elif choice == "report":
            # show resources left
            print(f"Water: {resources['water']}ml")
            print(f"Milk: {resources.get('milk', 0)}ml")
            print(f"Coffee: {resources['coffee']}g")
            print(f"Profit: ${profit}")
        elif choice == "refill":
            try:
                add_water = int(input("How much water to add (ml)? "))
                add_milk = int(input("How much milk to add (ml)? "))
                add_coffee = int(input("How much coffee to add (g)? "))
            except ValueError:
                print("Invalid input. Please enter numbers only.")
                continue

            resources["water"] += add_water
            resources["milk"] += add_milk
            resources["coffee"] += add_coffee
            print("Machine refilled successfully!")
            print(f"Current resources: {resources}")
        elif choice in MENU:
            drink = MENU[choice]
            if is_resource_sufficient(drink["ingredients"]):
                    payment = process_coins()
                    if is_transaction_successful(payment, drink["cost"]):
                        make_coffee(choice, drink["ingredients"])
        else:
            print("Sorry, I don't understand that.")



coffee_machine()
