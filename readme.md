
# 🧾 BILLIFY – Smart Billing & Sales Management System

BILLIFY is a Python-based Smart Billing and Sales Management System built using Streamlit, MySQL, and data visualization libraries. It helps businesses manage customer orders, generate bills, track revenue, and analyze sales performance through an interactive dashboard.

The system provides an organized way to manage sales records while generating meaningful business insights through visual analytics.

---

## 🚀 Key Features

### 📊 1. Business Dashboard
- Total Revenue Tracking
- Total Customers
- Average Sales
- Total Orders
- Top Performing Product
- Top Performing Category
- Recent 5 Orders Overview

### 📝 2. Add New Orders
- Customer Details Management
- City Selection
- Product and Category Selection
- Automatic Brand and Price Display
- Quantity-Based Billing
- Automatic Discount Calculation
- Real-Time Bill Summary
- Order ID Validation
- Future Date Validation
- Quantity Validation

### 📋 3. View Orders
- Display All Order Records
- Total Records Count
- Interactive Data Table
- Export Sales Data to CSV

### 📈 4. Sales Analysis
- Category-wise Sales Analysis
- City-wise Average Sales Analysis
- Order Amount Distribution
- Daily Sales Trend
- Interactive Business Insights through Visualizations

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core Programming |
| Streamlit | Web Application Interface |
| MySQL | Database Management |
| Pandas | Data Manipulation |
| NumPy | Numerical Operations |
| Seaborn | Data Visualization |
| Matplotlib | Data Visualization |
| CSV | Data Export and Storage |

---

## 🗂️ Project Structure

```text
BILLIFY/
│
├── database/
│   ├── __pycache__/
│   └── database.py
│
├── data/
│   └── orders.csv
│
├── app.py
├── README.md
└── requirements.txt
```

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/billify-sales-management-system.git
```

### 2. Navigate to Project Directory

```bash
cd billify-sales-management-system
```

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 4. Configure MySQL Database

- Install and open MySQL.
- Configure your database connection inside `database/database.py`.
- Create the required database and orders table.
- Ensure the database connection is working.

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your default web browser.

---

## 💰 Automatic Discount System

BILLIFY automatically calculates discounts based on the original order amount.

| Order Amount | Discount |
|---|---:|
| Above ₹40,000 | 20% |
| Above ₹30,000 | 10% |
| Above ₹20,000 | 5% |
| ₹20,000 or Below | 0% |

The final bill amount is calculated automatically after applying the applicable discount.

---

## 📊 Business Analytics

The application provides visual insights into business performance through:

- Category-wise Revenue Comparison
- City-wise Average Order Value
- Order Amount Distribution
- Daily Revenue Trends

These visualizations help understand sales patterns and identify top-performing categories and products.

---

## 🎯 Project Objectives

- Simplify billing and order management.
- Maintain organized customer and sales records.
- Automate discount calculations.
- Track business revenue and sales performance.
- Generate useful insights through data visualization.
- Provide an interactive and user-friendly business dashboard.

---



## 👨‍💻 Developer

**Ansh Singh Negi**

BCA Graduate | Python | Data Analytics | Machine Learning

---

