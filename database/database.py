import mysql.connector

from database.config import CONFIG, DB_NAME


def create_conn():
    return mysql.connector.connect(database=DB_NAME, **CONFIG)


def setup_database():

    mydb = mysql.connector.connect(**CONFIG)
    cursor = mydb.cursor()

    cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{DB_NAME}`")
    cursor.execute(f"USE `{DB_NAME}`")

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            customer_id INT AUTO_INCREMENT PRIMARY KEY,
            customer_name VARCHAR(100) NOT NULL,
            phone_number VARCHAR(10),
            customer_city VARCHAR(50) NOT NULL,
            order_date DATE NOT NULL,
            product_name VARCHAR(150) NOT NULL,
            category VARCHAR(50) NOT NULL,
            brand VARCHAR(50) NOT NULL,
            order_id INT NOT NULL UNIQUE,
            quantity INT NOT NULL,
            unit_price DOUBLE NOT NULL,
            cost_price DOUBLE NOT NULL,
            discount DOUBLE NOT NULL,
            total_amount DOUBLE NOT NULL,
            color VARCHAR(30),
            size VARCHAR(20)
        )
    """)

    # Existing table columns check
    cursor.execute("SHOW COLUMNS FROM orders")
    existing_columns = [row[0] for row in cursor.fetchall()]

    if "phone_number" not in existing_columns:
        cursor.execute("""
            ALTER TABLE orders
            ADD COLUMN phone_number VARCHAR(10)
            AFTER customer_name
        """)

    if "color" not in existing_columns:
        cursor.execute("""
            ALTER TABLE orders
            ADD COLUMN color VARCHAR(30)
        """)

    if "size" not in existing_columns:
        cursor.execute("""
            ALTER TABLE orders
            ADD COLUMN size VARCHAR(20)
        """)

    mydb.commit()
    cursor.close()
    mydb.close()


def insert(values):

    mydb = create_conn()
    cursor = mydb.cursor()

    cursor.execute("""
        INSERT INTO orders (
            customer_name,
            phone_number,
            customer_city,
            order_date,
            product_name,
            category,
            brand,
            order_id,
            quantity,
            unit_price,
            cost_price,
            discount,
            total_amount,
            color,
            size
        )
        VALUES (
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s
        )
    """, values)

    mydb.commit()
    cursor.close()
    mydb.close()


def fetch_record():

    mydb = create_conn()
    cursor = mydb.cursor()

    cursor.execute("""
        SELECT
            customer_id,
            customer_name,
            phone_number,
            customer_city,
            order_date,
            product_name,
            category,
            brand,
            order_id,
            quantity,
            unit_price,
            cost_price,
            discount,
            total_amount,
            color,
            size
        FROM orders
        ORDER BY customer_id
    """)

    records = cursor.fetchall()

    cursor.close()
    mydb.close()

    return records


def delete_records():

    mydb = create_conn()
    cursor = mydb.cursor()

    cursor.execute("DELETE FROM orders")

    mydb.commit()
    cursor.close()
    mydb.close()


setup_database()