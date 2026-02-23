# main.py

# Initial resources
resources = {
    "bread": 12,   # slices
    "ham": 18,     # slices
    "cheese": 24   # ounces
}

# Recipes
recipes = {
    "small": {
        "ingredients": {
            "bread": 2,
            "ham": 4,
            "cheese": 4
        },
        "cost": 1.75
    },
    "medium": {
        "ingredients": {
            "bread": 4,
            "ham": 6,
            "cheese": 8
        },
        "cost": 3.25
    },
    "large": {
        "ingredients": {
            "bread": 6,
            "ham": 8,
            "cheese": 12
        },
        "cost": 5.50
    }
}


def check_resources(ingredients):
    for item in ingredients:
        if ingredients[item] > resources[item]:
            print(f"Sorry there is not enough {item}.")
            return False
    return True


def process_coins():
    print("Please insert coins.")
    large_dollars = int(input("how many large dollars?: "))
    half_dollars = int(input("how many half dollars?: "))
    quarters = int(input("how many quarters?: "))
    nickels = int(input("how many nickels?: "))

    total = (
        large_dollars * 1.00 +
        half_dollars * 0.50 +
        quarters * 0.25 +
        nickels * 0.05
    )
    return total


def transaction_result(coins, cost):
    if coins < cost:
        print("Sorry that's not enough money. Money refunded.")
        return False
    change = round(coins - cost, 2)
    print(f"Here is ${change} in change.")
    return True


def make_sandwich(sandwich_size, ingredients):
    for item in ingredients:
        resources[item] -= ingredients[item]
    print(f"{sandwich_size} sandwich is ready. Bon appetit!")


machine_on = True

while machine_on:
    choice = input("What would you like? (small/ medium/ large/ off/ report): ").lower()

    if choice == "off":
        machine_on = False

    elif choice == "report":
        print(f"Bread: {resources['bread']} slice(s)")
        print(f"Ham: {resources['ham']} slice(s)")
        print(f"Cheese: {resources['cheese']} pound(s)")

    elif choice in recipes:
        sandwich = recipes[choice]
        if check_resources(sandwich["ingredients"]):
            payment = process_coins()
            if transaction_result(payment, sandwich["cost"]):
                make_sandwich(choice, sandwich["ingredients"])

    else:
        print("Invalid selection. Please try again.")
