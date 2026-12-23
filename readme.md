# 🧾 BILLIFY – Smart Sales Management System

BILLIFY is a Smart Sales Management System developed using Python, Streamlit, and MySQL. It helps manage customer orders, maintain sales records, calculate discounts automatically, and analyze sales information through an interactive interface.

## ✨ Features

- **Dashboard:** View important sales information and business statistics.
- **Sales Management:** Add and manage customer orders.
- **Customer Details:** Store customer names, phone numbers, and city information.
- **Product Management:** Maintain product details, categories, brands, colors, and sizes.
- **Automatic Discount Calculation:** Apply discounts based on the total order amount.
- **MySQL Integration:** Store and retrieve sales records using a MySQL database.
- **Order Management:** Maintain unique order IDs and track order details.
- **Data Export:** Maintain sales records in CSV format.
- **Data Validation:** Validate customer information, order dates, quantities, and order details.

## 💰 Discount Rules

| Order Amount | Discount |
|---|---:|
| Above ₹40,000 | 20% |
| Above ₹30,000 | 10% |
| Above ₹20,000 | 5% |
| ₹20,000 or below | 0% |

## ✅ Validations

- Customer name must contain at least 3 characters.
- Customer name should contain only alphabets and spaces.
- Order date cannot be a future date.
- Quantity must be between 1 and 15.
- Order ID must be unique.
- Required customer and product information must be provided.

## 🛠️ Technologies Used

- Python
- Streamlit
- MySQL
- MySQL Connector
- Pandas
- NumPy
- Matplotlib
- Seaborn

## 📂 Project Structure

```text
BILLIFY-Smart-Sales-Management/
│
├── data/
│   └── orders.csv
│
├── database/
│   ├── config.example.py
│   ├── config.py
│   └── database.py
│
├── .gitignore
├── app.py
├── README.md
└── requirements.txt
```

## ⚙️ Installation & Setup

### 1. Create a Folder

Create a new folder on your Desktop named:

```text
BILLIFY Smart Sales Management
```

### 2. Open the Folder in VS Code

Open VS Code and select:

**File → Open Folder → BILLIFY Smart Sales Management**

### 3. Open the Terminal

In VS Code, select:

**Terminal → New Terminal**

### 4. Clone the Repository

```bash
git clone https://github.com/anshnegi2005/BILLIFY-Smart-Sales-Management.git .
```

### 5. Create a Virtual Environment

```bash
python -m venv venv
```

### 6. Activate the Virtual Environment

```bash
venv\Scripts\activate
```

### 7. Install Dependencies

```bash
pip install -r requirements.txt
```

### 8. Configure MySQL

Make sure MySQL Server is installed and running.

Create your local configuration file by copying the example file:

```powershell
Copy-Item database/config.example.py database/config.py
```

Open `database/config.py` and enter your own MySQL credentials:

```python
CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "YOUR_MYSQL_PASSWORD"
}

DB_NAME = "retail_db"
```

Replace `YOUR_MYSQL_PASSWORD` with your own MySQL password.

### 9. Run the Application

```bash
streamlit run app.py
```

The application uses MySQL to store and retrieve order records. Make sure your database connection details are configured correctly before running it.

## 🗄️ Database Information

BILLIFY uses MySQL for managing customer and order information.

**Database Name:** `retail_db`

**Orders Table:** `orders`

The orders table stores information such as:

- Customer ID
- Customer Name
- Phone Number
- Customer City
- Order Date
- Product Name
- Category
- Brand
- Order ID
- Quantity
- Unit Price
- Cost Price
- Discount
- Total Amount
- Color
- Size

The database setup and database operations are handled through `database/database.py`.

## 📄 CSV Data

The project contains an `orders.csv` file inside the `data` folder for CSV-based sales records.

## ⚠️ Important Notes

- MySQL Server must be running before starting the application.
- Configure your own MySQL credentials before running the project.
- `database/config.example.py` is provided as a template.
- Local MySQL databases and records are not automatically transferred when cloning the repository.

## 👨‍💻 Author

**Ansh Negi**

BCA Graduate (2026) | Aspiring Data Scientist

- GitHub: [anshnegi2005](https://github.com/anshnegi2005)
- Project Repository: [BILLIFY – Smart Sales Management System](https://github.com/anshnegi2005/BILLIFY-Smart-Sales-Management)