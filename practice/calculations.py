import csv


def load_transactions(filepath):
    transactions = []
    with open(filepath, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            transactions.append(row)
    return transactions
    pass


def calculate_total(transactions):
    total = 0
    for transaction in transactions:
        total += float(transaction["amount"])
    return total


def calculate_fraud_rate(transactions):
    fraud_count = 0
    total_count = 0
    for transaction in transactions:
        total_count += 1
        if transaction["is_fraud"] == "1":
            fraud_count += 1
    return (fraud_count / total_count)*100 if total_count > 0 else 0


def customer_spending(transactions):
    total_spend = {}
    for transaction in transactions:
        customer_id = transaction["customer_id"]
        amount = float(transaction["amount"])
        if customer_id in total_spend:
            total_spend[customer_id] += amount
        else:
            total_spend[customer_id] = amount
    return total_spend