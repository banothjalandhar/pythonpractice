import pandas as pd


# Load sales data from CSV with specified encoding
def load_sales_data(file_path):
    return pd.read_csv(file_path, encoding='latin1')


# Calculate total sales revenue
def calculate_total_sales(sales_data):
    return (sales_data['QUANTITYORDERED'] * sales_data['PRICEEACH']).sum()


# Identify best-selling products
def identify_best_selling_products(sales_data):
    return sales_data.groupby('PRODUCTCODE')['QUANTITYORDERED'].sum().nlargest(3)


# Calculate average transaction value
def calculate_average_transaction_value(sales_data):
    return sales_data.groupby('ORDERNUMBER')['PRICEEACH'].sum().mean()


# Generate customer reports
def generate_customer_report(sales_data, customer_name):
    customer_data = sales_data[sales_data['CUSTOMERNAME'] == customer_name]
    total_spent = (customer_data['QUANTITYORDERED'] * customer_data['PRICEEACH']).sum()
    num_transactions = customer_data['ORDERNUMBER'].nunique()
    return total_spent, num_transactions


# Main function
def main():
    # Load sales data
    file_path = r'C:\Users\banot\sales_data_sample.csv'
    sales_data = load_sales_data(file_path)

    # Calculate total sales revenue
    total_sales = calculate_total_sales(sales_data)
    print("Total Sales Revenue:", total_sales)

    # Identify best-selling products
    best_selling_products = identify_best_selling_products(sales_data)
    print("Best Selling Products:")
    print(best_selling_products)

    # Calculate average transaction value
    avg_transaction_value = calculate_average_transaction_value(sales_data)
    print("Average Transaction Value:", avg_transaction_value)

    # Generate customer reports
    customer_name = input("Enter customer name: ")
    total_spent, num_transactions = generate_customer_report(sales_data, customer_name)
    print("Customer Report for", customer_name)
    print("Total Amount Spent:", total_spent)
    print("Number of Transactions:", num_transactions)


# Entry point of the program
if __name__ == "__main__":
    main()
