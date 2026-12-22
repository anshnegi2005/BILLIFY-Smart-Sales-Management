# BILLIFY – Smart Billing & Sales Management System

BILLIFY is a **Smart Billing and Sales Management System** developed using Python, Streamlit, and MySQL. It helps manage customer orders, maintain sales records, calculate discounts, and analyze business performance through an interactive dashboard.

## Features

- **Dashboard:** View total revenue, total customers, average sales, and order statistics.
- **Add Record:** Add customer details, product information, and new sales orders.
- **Automatic Discount Calculation:** Apply discounts based on order amount.
- **View Records:** Display and manage all stored sales records.
- **Delete Records:** Remove all sales records when required.
- **Download CSV:** Export sales records for offline use.
- **Sales Analysis:** Visualize sales trends, category distribution, city-wise sales, and order amount ranges.
- **Automatic Database Setup:** Automatically creates the MySQL database and required table.

## Technologies Used

- Python
- Streamlit
- MySQL
- Pandas
- Plotly
- Matplotlib
- Seaborn
- MySQL Connector

## Installation & Setup

### 1. Create a Project Folder

Create a new folder on your computer with the name `BILLIFY`.

### 2. Open Terminal

Open the newly created `BILLIFY` folder in VS Code.

Open the terminal inside VS Code using:

```bash
Ctrl + `
```

Make sure your terminal is inside the `BILLIFY` folder.

### 3. Clone the Repository

Run the following command:

```bash
git clone https://github.com/anshnegi2005/BILLIFY-Smart-Sales-Management.git .
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure MySQL

Create a `config.py` file inside the `database` folder.

Add your MySQL connection details:

```python
CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "YOUR_MYSQL_PASSWORD"
}

DB_NAME = "retail_db"
```

Replace `YOUR_MYSQL_PASSWORD` with your MySQL password.

**Note:** The application automatically creates the database and required table when connected to MySQL.

### 6. Run the Application

```bash
streamlit run app.py
```

## Discount Policy

| Order Amount | Discount |
|---|---:|
| Above ₹40,000 | 20% |
| Above ₹30,000 | 10% |
| Above ₹20,000 | 5% |
| ₹20,000 or below | 0% |

## Database

BILLIFY uses MySQL to store customer and order information. Sales records can also be exported as a CSV file for further analysis.

## Project Purpose

The main objective of BILLIFY is to simplify billing operations, organize sales records, and provide meaningful business insights through data visualization.

---

**Developed by [Ansh Negi](https://github.com/anshnegi2005)**

*Smart Billing. Simple Management. Better Insights.*