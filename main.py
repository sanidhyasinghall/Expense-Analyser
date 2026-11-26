import csv
import os
import datetime
import matplotlib.pyplot as plt

DATA_FILE = "expenses.csv"
MONTHLY_BUDGET = 25000.0

def initialize_file():
    
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount", "Description"])

            writer.writerow(["2026-10-01", "Food", "1500.0", "Grocery shopping"])
            writer.writerow(["2026-10-01", "Rent", "12000.0", "October house rent"])
            writer.writerow(["2026-10-02", "Utilities", "2500.0", "Electricity bill"])
            writer.writerow(["2026-10-02", "Entertainment", "1800.0", "Weekend outing"])
            writer.writerow(["2026-10-03", "Food", "800.0", "Dinner with friends"])
            writer.writerow(["2026-10-03", "Transport", "1200.0", "Monthly metro pass"])

def load_expenses():
    expenses = []
    if not os.path.exists(DATA_FILE):
        initialize_file()
    
    try:
        with open(DATA_FILE, mode='r', newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    expenses.append({
                        "Date": row["Date"],
                        "Category": row["Category"],
                        "Amount": float(row["Amount"]),
                        "Description": row["Description"]
                    })
                except (ValueError, KeyError):
                    continue
    except Exception as e:
        print(f"Error reading data file: {e}")
    return expenses

def add_expense():

    print("\n--- Add New Expense ---")
    
    date_str = input("Enter date (YYYY-MM-DD) (Leave blank for today): ").strip()
    if not date_str:
        date_str = datetime.date.today().strftime("%Y-%m-%d")
    else:
        try:
            datetime.datetime.strptime(date_str, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format use YYYY-MM-DD.")
            return

    category = input("Enter category (Food, Rent, Utilities, Transport, Entertainment): ").strip().title()
    if not category:
        print("Category cannot be empty.")
        return

    try:
        amount = float(input("Enter amount: "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Invalid amount")
        return

    description = input("Enter a brief description: ").strip()
    if not description:
        description = "N/A"

    try:
        with open(DATA_FILE, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([date_str, category, amount, description])
        print(">> Expense recorded successfully!")
    except Exception as e:
        print(f"Error saving expense: {e}")

def view_expenses(expenses):

    print("\n" + "=" * 60)
    print(f"{'Date':<12} | {'Category':<15} | {'Amount (INR)':<12} | {'Description'}")
    print("=" * 60)
    if not expenses:
        print("No expense records found.")
        return
    for item in expenses:
        print(f"{item['Date']:<12} | {item['Category']:<15} | {item['Amount']:<12.2f} | {item['Description']}")
    print("=" * 60)

def analyze_expenses(expenses, monthly_budget):

    print("\n" + "=" * 60)
    print("        EXPENSE & BUDGET ANALYSIS REPORT")
    print("=" * 60)
    
    if not expenses:
        print("No expenses recorded yet to analyze.")
        return

    total_spent = sum(item['Amount'] for item in expenses)
    category_totals = {}
    
    for item in expenses:
        cat = item['Category']
        category_totals[cat] = category_totals.get(cat, 0.0) + item['Amount']

    ranked_categories = sorted(category_totals.items(), key=lambda x: x[1], reverse=True)

    print(f"Total Expenditure  : INR {total_spent:,.2f}")
    print(f"Monthly Budget     : INR {monthly_budget:,.2f}")
    remaining_budget = monthly_budget - total_spent
    
    if remaining_budget >= 0:
        print(f"Remaining Balance  : INR {remaining_budget:,.2f} (Within Budget)")
    else:
        print(f"Budget Overrun     : INR {abs(remaining_budget):,.2f} (EXCEEDED)")

    print("\n-- Category Breakdown & Ranking --")
    for rank, (cat, cat_total) in enumerate(ranked_categories, start=1):
        percentage = (cat_total / total_spent) * 100
        print(f"{rank}. {cat:<15}: INR {cat_total:10.2f} ({percentage:5.1f}% of total)")


    print("\n-- Smart Budget Recommendations --")
    highest_cat, highest_amt = ranked_categories[0]
    highest_pct = (highest_amt / total_spent) * 100

    if total_spent > monthly_budget:
        print(" ALERT: Total spending has crossed your monthly threshold.")
        print(f" Suggestion: Cut back on '{highest_cat}', which accounts for {highest_pct:.1f}% of overall expenses.")
    elif total_spent > (0.85 * monthly_budget):
        print(" WARNING: You have utilized over 85% of your set monthly budget.")
        print(" Suggestion: Limit discretionary purchases for the remainder of the month.")
    else:
        print("Your spending is well within budget limits.")

    if highest_pct > 40:
        print(f" NOTICE: High expenditure concentrated in '{highest_cat}' ({highest_pct:.1f}%).")
        print(" Recommendation: Audit this category to avoid unexpected financial stress.")

def generate_visualization(expenses):

    if not expenses:
        print("\nNo data available to generate charts.")
        return

    category_totals = {}
    for item in expenses:
        cat = item['Category']
        category_totals[cat] = category_totals.get(cat, 0.0) + item['Amount']

    categories = list(category_totals.keys())
    amounts = list(category_totals.values())

    plt.figure(figsize=(8, 6))
    plt.pie(amounts, labels=categories, autopct='%1.1f%%', startangle=140, colors=plt.cm.Paired.colors)
    plt.title('Expense Distribution by Category')
    plt.tight_layout()
    print("\n>> Displaying graphical expense distribution chart...")
    plt.show()

def main():

    initialize_file()
    current_budget = MONTHLY_BUDGET
    
    while True:
        print("\n" + "=" * 40)
        print(" PERSONAL EXPENSE & BUDGET ANALYZER")
        print("=" * 40)
        print("1. Add New Expense")
        print("2. View All Expenses")
        print("3. Run Expense & Budget Analysis")
        print("4. Generate Category Chart")
        print("5. Set Monthly Budget Target")
        print("6. Exit")
        
        choice = input("\nEnter your choice: ").strip()
        
        if choice == '1':
            add_expense()
        elif choice == '2':
            expenses = load_expenses()
            view_expenses(expenses)
        elif choice == '3':
            expenses = load_expenses()
            analyze_expenses(expenses, current_budget)
        elif choice == '4':
            expenses = load_expenses()
            generate_visualization(expenses)
        elif choice == '5':
            try:
                new_b = float(input("Enter new monthly budget threshold: "))
                if new_b > 0:
                    current_budget = new_b
                    print(f">> Budget successfully updated to INR {current_budget:,.2f}")
                else:
                    print("Budget must be positive.")
            except ValueError:
                print("Invalid numerical input.")
        elif choice == '6':
            print("\nThank you for using Personal Expense & Budget Analyzer")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()