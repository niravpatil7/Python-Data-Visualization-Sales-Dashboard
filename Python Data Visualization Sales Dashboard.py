import numpy as np
import matplotlib.pyplot as plt

def main():
    print("🚀 Generating NumPy Data and launching Matplotlib Dashboard...")
    
    # Concept 1: NumPy Arrays
    # Simulating 6 months of sales (Jan-Jun) for 3 different tech products
    # Rows = Products, Columns = Months
    products = ['Laptops', 'Monitors', 'Keyboards']
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
    
    sales_data = np.array([
        [120, 150, 130, 170, 160, 200],  # Laptops
        [90, 110, 100, 140, 150, 180],   # Monitors
        [200, 190, 210, 230, 220, 250]   # Keyboards
    ])

    # Concept 2: Array Slicing
    # Extracting only the First Quarter (Q1) sales (First 3 months / columns)
    q1_sales = sales_data[:, :3]
    print("\n📊 Q1 Sales Data (NumPy Slicing - Jan to Mar):")
    print(q1_sales)

    # Calculate total sales per product for the charts
    total_sales = np.sum(sales_data, axis=1)

    # Concept 3: Matplotlib Dashboard (Line, Bar, Pie)
    # Create a figure with 3 subplots side-by-side
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(15, 5))
    fig.suptitle('📈 Q1-Q2 Tech Sales Analysis Dashboard', fontsize=16, fontweight='bold')

    # 1. Line Chart: Monthly Trend for Laptops
    ax1.plot(months, sales_data[0], marker='o', color='b', linewidth=2)
    ax1.set_title('Laptop Sales Trend')
    ax1.set_xlabel('Months')
    ax1.set_ylabel('Units Sold')
    ax1.grid(True, linestyle='--', alpha=0.6)

    # 2. Bar Chart: Total Sales per Product
    colors = ['#1f77b4', '#ff7f0e', '#2ca02c']
    ax2.bar(products, total_sales, color=colors)
    ax2.set_title('Total Units Sold by Product')
    ax2.set_ylabel('Total Units')

    # 3. Pie Chart: Market Share
    ax3.pie(total_sales, labels=products, autopct='%1.1f%%', startangle=140, colors=colors)
    ax3.set_title('Revenue Distribution')

    # Adjust layout so they don't overlap, then show the window!
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()