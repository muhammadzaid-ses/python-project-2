def get_expense_input():
    raw_value = input("Enter an expense amount (or type 'quit' to finish): ").strip()

    if raw_value.lower() == "quit":
        return "quit"

    try:
        expense = float(raw_value)
        if expense < 0:
            print("Expense cannot be negative. Please try again.")
            return None
        return expense
    except ValueError:
        print("Invalid input. Please enter a numeric value.")
        return None


def main():
    total = 0.0
    expense_count = 0

    print("=== EXPENSE TRACKER ===")
    print("Log your expenses one at a time. Type 'quit' when you're done.\n")

    while True:
        expense = get_expense_input()

        if expense == "quit":
            break
        elif expense is None:
            continue

        total += expense
        expense_count += 1
        print(f"Added ${expense:.2f}. Running total: ${total:.2f}\n")

    print("\n=== SUMMARY ===")
    print(f"Total expenses logged: {expense_count}")
    print(f"FINAL TOTAL: ${total:.2f}")


if __name__ == "__main__":
    main()
