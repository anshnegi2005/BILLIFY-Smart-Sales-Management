import mysql.connector


def create_conn():

    mydb=mysql.connector.connect(
        host="localhost",
        user="root",
        password="Ansh@123",
        db="retail_db"

    )

    return mydb


mydb=create_conn()

if mydb.is_connected():
    print("database connected")
else:
    print("not connected")



def insert(values):
    mydb = create_conn()
    cursor = mydb.cursor()
    query = "INSERT INTO orders (customer_name, customer_city, order_date, product_name, category, brand, order_id, quantity, unit_price, cost_price, discount, total_amount) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"

    cursor.execute(query, values)
    print("data inserteed")
    mydb.commit()

    cursor.close()
    mydb.close()


def fetch_record():
    mydb = create_conn()
    cursor = mydb.cursor()
    query="select * from orders"
    cursor.execute(query)

    records=cursor.fetchall()
    cursor.close()
    mydb.close()
    return records



