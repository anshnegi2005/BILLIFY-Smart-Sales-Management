import mysql.connector

from database.config import CONFIG, DB_NAME


def create_conn():
    return mysql.connector.connect(database=DB_NAME, **CONFIG)


def setup_database():
    # Pehle bina database ke connect karo, taaki use create kar sakein
    mydb = mysql.connector.connect(**CONFIG)
    cursor = mydb.cursor()
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{DB_NAME}`")
    cursor.execute(f"USE `{DB_NAME}`")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            customer_id   INT AUTO_INCREMENT PRIMARY KEY,
            customer_name VARCHAR(100) NOT NULL,
            customer_city VARCHAR(50) NOT NULL,
            order_date    DATE NOT NULL,
            product_name  VARCHAR(100) NOT NULL,
            category      VARCHAR(50) NOT NULL,
            brand         VARCHAR(50) NOT NULL,
            order_id      INT NOT NULL UNIQUE,
            quantity      INT NOT NULL,
            unit_price    DOUBLE NOT NULL,
            cost_price    DOUBLE NOT NULL,
            discount      DOUBLE NOT NULL,
            total_amount  DOUBLE NOT NULL
        )
    """)
    mydb.commit()
    cursor.close()
    mydb.close()


def insert(values):
    mydb = create_conn()
    cursor = mydb.cursor()
    cursor.execute(
        """INSERT INTO orders (customer_name, customer_city, order_date,
           product_name, category, brand, order_id, quantity, unit_price,
           cost_price, discount, total_amount)
           VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
        values
    )
    mydb.commit()
    cursor.close()
    mydb.close()


def fetch_record():
    mydb = create_conn()
    cursor = mydb.cursor()
    cursor.execute("SELECT * FROM orders ORDER BY customer_id")
    records = cursor.fetchall()
    cursor.close()
    mydb.close()
    return records


setup_database()