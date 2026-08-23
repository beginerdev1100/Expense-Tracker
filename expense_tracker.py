import sqlite3

conn = sqlite3.connect('expenses.db') 
cursor = conn.cursor()

def to_cents(amount: str):
    return round(float(amount) * 100)

def to_dollars(amounts: list):
    total = 0
    for i in amounts:
        total += i
    return total / 100

def main():
    categories = ['food', 'transport', 'fun', 'other']

    for category in categories:
        cursor.execute(f'''
            CREATE TABLE IF NOT EXISTS {category} (
                expense TEXT,
                cost INTEGER
            )
        ''')

    while True:
        user = input("Track Expense Here (format like -> category(food, transport, fun, or other)-expense_name-price example 10.11) type A to get a summary and B to quit: ")
        if user.lower() == "b":
            break
        elif user.lower() == "a":
            for category in categories:
                cursor_object = cursor.execute(f'SELECT cost FROM {category}')
                tuple_ = cursor_object.fetchall()
                costs = []
                for i in tuple_:
                    for x in i:
                        costs.append(x)
                print(f"You have spent {to_dollars(costs)} this month on {category}")
                costs = []
            continue

        try:
            text = user.split("-")
            money_str = text[2]
            name = text[1]
            category = text[0]
            money = to_cents(money_str)
        except (IndexError, ValueError):
            print("Please try again and make sure your response format is category(food, transport, fun, or other)-expense_name-price example 10.11)")
            continue

        if category in categories:
            cursor.execute(
                f"INSERT INTO {category} (expense, cost) VALUES (?, ?)",
                (name, money)
            )
            print(f"Added {name}: ${money / 100} to {category}")
        else:
            print(f"{category} is not a valid category")

        conn.commit()
    conn.close()
        
main()
