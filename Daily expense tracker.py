
categories = {"food", "travel", "study", "fun"}
expenses = []


def get_expense():
            c1 = input("Category: ").strip().lower()
            while c1 not in categories:
                print("Not a valid category!")
                c1 = input("Category: ").strip().lower()

            else:
                a1 = input("Amount: ")
                while not a1.isdigit() and int(a1)>0:
                    print("Please enter a positive whole number")
                    a1 = input("Amount: ")
                expenses.append((c1, int(a1)))


def summarize(expenses):
    e = {}
    for category, amount in expenses:
        # for category in dict e, add  
        e[category] = e.get(category, 0) + amount
    return e

    
def print_report(totals, budget=500):
    print(f"--- Expense Report ---")

    total = 0
    am = 0  
    top_category = ""

    for category, amount in totals.items():
        print(f"{category}: ₹{amount}")

    for category, amount in totals.items():
        total += amount
        print(f"Total: ₹{total}")

    for category, amount in totals.items():
        if amount > am:
            am = amount
            top_category = category
            print(f"Highest spend: {category}")
    if total > budget:
         print(f"Over budget by ₹{total-budget}")
    else:
        print(f"Within budget! ₹{budget-total} left")

def main():
    expense = input("Add expense? (yes/no): ").strip().lower()

    while expense != "no":
        if expense == "yes":
            get_expense()
            expense = input("Add expense? (yes/no): ").strip().lower()
        else:
            break

    print(expenses)

    totals = summarize(expenses)
    print(totals)

    print_report(totals, budget=500)
    
main()
