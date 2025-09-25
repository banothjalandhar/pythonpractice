import pandas as pd
import matplotlib.pyplot as plt


# Function to load sales data from CSV file
def load_sales_data(file_path):
    return pd.read_csv(file_path, encoding='latin1')


# Function to display summary statistics
def display_summary_statistics(sales_data):
    print("Summary Statistics:")
    print(sales_data.describe())


# Function to visualize data with histograms
def visualize_histograms(sales_data):
    plt.figure(figsize=(10, 8))
    sales_data.hist()
    plt.suptitle('Histograms of Sales Data')
    plt.show()


# Function to visualize data with boxplots
def visualize_boxplots(sales_data):
    plt.figure(figsize=(10, 8))
    sales_data.boxplot()
    plt.title('Boxplot of Sales Data')
    plt.show()


# Main function
def main():
    # Load sales data
    file_path = r'C:\Users\banot\sales_data_sample.csv'
    sales_data = load_sales_data(file_path)

    # Display summary statistics
    display_summary_statistics(sales_data)

    # Visualize data with histograms
    visualize_histograms(sales_data)

    # Visualize data with boxplots
    visualize_boxplots(sales_data)


# Entry point of the program
if __name__ == "__main__":
    main()
