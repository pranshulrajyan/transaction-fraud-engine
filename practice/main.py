from calculations import load_transactions
from calculations import calculate_total
from calculations import calculate_fraud_rate
from calculations import customer_spending

transactions = load_transactions(
    'data/transactions_sample.csv'
)
total = calculate_total(transactions)
fraud_rate = calculate_fraud_rate(transactions)
spending = customer_spending(transactions) 

print("Total transactions:", len(transactions))
print("Total amount:", total)
print("Fraud rate:", fraud_rate, "%")

print("Customer spending:")
for customer_id, amount in spending.items():
    print(customer_id, ":", amount)