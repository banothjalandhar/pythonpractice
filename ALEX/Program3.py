import pandas as pd


# Load sales data from CSV file
def load_sales_data(file_path):
    return pd.read_csv(file_path, encoding='latin1')


# Calculate total sales revenue
def calculate_total_sales(sales_data):
    total_sales = (sales_data['QUANTITYORDERED'] * sales_data['PRICEEACH']).sum()
    return total_sales


# Identify top 3 best-selling products
def identify_best_selling_products(sales_data):
    product_sales = sales_data.groupby('PRODUCTCODE')['QUANTITYORDERED'].sum()
    best_selling_products = product_sales.nlargest(3)
    return best_selling_products.index.tolist()


# Calculate average transaction value
def calculate_average_transaction_value(sales_data):
    avg_transaction_value = sales_data.groupby('ORDERNUMBER')['PRICEEACH'].sum().mean()
    return avg_transaction_value


# Generate customer reports
def generate_customer_reports(sales_data, customer_name):
    customer_data = sales_data[sales_data['CUSTOMERNAME'] == customer_name]
    total_amount_spent = (customer_data['QUANTITYORDERED'] * customer_data['PRICEEACH']).sum()
    num_transactions = customer_data['ORDERNUMBER'].nunique()
    return {'customer_name': customer_name, 'total_amount_spent': total_amount_spent,
            'num_transactions': num_transactions}


# Main function
def main():
    # Load sales data
    file_path = r'C:\Users\banot\sales_data_sample.csv'  # Replace with actual file path
    sales_data = load_sales_data(file_path)

    # Calculate total sales revenue
    total_sales = calculate_total_sales(sales_data)
    print("Total Sales Revenue:", total_sales)

    # Identify best-selling products
    best_selling_products = identify_best_selling_products(sales_data)
    print("Best Selling Products:", best_selling_products)

    # Calculate average transaction value
    avg_transaction_value = calculate_average_transaction_value(sales_data)
    print("Average Transaction Value:", avg_transaction_value)

    # Generate customer reports
    customer_name = input("Enter customer name: ")
    customer_report = generate_customer_reports(sales_data, customer_name)
    print("Customer Report for", customer_report['customer_name'])
    print("Total Amount Spent:", customer_report['total_amount_spent'])
    print("Number of Transactions:", customer_report['num_transactions'])


# Entry point of the program
if __name__ == "__main__":
    main()
