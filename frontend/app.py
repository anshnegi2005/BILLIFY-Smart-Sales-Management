import streamlit as st
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from pathlib import Path
from datetime import date


st.set_page_config(
    page_title="BILLIFY | Sales Management",
    page_icon="🧾",
    layout="wide"
)

DATA_PATH = Path("data/orders.csv")

DATA_PATH.parent.mkdir(parents=True, exist_ok=True)

columns = [
    "customer_id",
    "customer_name",
    "customer_city",
    "order_date",
    "product_name",
    "category",
    "brand",
    "order_id",
    "quantity",
    "unit_price",
    "cost_price",
    "discount",
    "total_amount"
]


# CSV file nahi hai ya empty hai to sirf header ke saath bana do
if not DATA_PATH.exists() or DATA_PATH.stat().st_size == 0:
    pd.DataFrame(columns=columns).to_csv(DATA_PATH, index=False)

products = {
    "Electronics": {
        "iPhone 15": {"brand": "Apple", "unit_price": 60000, "cost_price": 52000},
        "Samsung S24": {"brand": "Samsung", "unit_price": 55000, "cost_price": 47000},
        "Sony Headphones": {"brand": "Sony", "unit_price": 5000, "cost_price": 3500},
        "Dell Laptop": {"brand": "Dell", "unit_price": 65000, "cost_price": 57000},
        "iPad": {"brand": "Apple", "unit_price": 40000, "cost_price": 34000}
    },
    "Clothing": {
        "T-Shirt": {"brand": "Nike", "unit_price": 1200, "cost_price": 700},
        "Jeans": {"brand": "Levis", "unit_price": 2500, "cost_price": 1600},
        "Shirt": {"brand": "Peter England", "unit_price": 1800, "cost_price": 1100},
        "Jacket": {"brand": "Zara", "unit_price": 3500, "cost_price": 2400},
        "Hoodie": {"brand": "Adidas", "unit_price": 2200, "cost_price": 1500}
    },
    "Footwear": {
        "Nike Shoes": {"brand": "Nike", "unit_price": 4000, "cost_price": 2800},
        "Adidas Sneakers": {"brand": "Adidas", "unit_price": 3500, "cost_price": 2500},
        "Puma Shoes": {"brand": "Puma", "unit_price": 3000, "cost_price": 2100},
        "Reebok Shoes": {"brand": "Reebok", "unit_price": 2800, "cost_price": 1900},
        "Formal Shoes": {"brand": "Bata", "unit_price": 2200, "cost_price": 1500}
    },
    "Home Appliances": {
        "Washing Machine": {"brand": "LG", "unit_price": 25000, "cost_price": 21000},
        "Refrigerator": {"brand": "Samsung", "unit_price": 30000, "cost_price": 26000},
        "Microwave": {"brand": "IFB", "unit_price": 12000, "cost_price": 9500},
        "Air Conditioner": {"brand": "Voltas", "unit_price": 40000, "cost_price": 35000},
        "Mixer Grinder": {"brand": "Philips", "unit_price": 4000, "cost_price": 2800}
    },
    "Medicine": {
        "Paracetamol": {"brand": "Dolo", "unit_price": 30, "cost_price": 20},
        "Cetirizine": {"brand": "Cipla", "unit_price": 25, "cost_price": 15},
        "Antacid": {"brand": "Digene", "unit_price": 120, "cost_price": 90},
        "Vitamin C": {"brand": "Limcee", "unit_price": 35, "cost_price": 25},
        "ORS": {"brand": "Electral", "unit_price": 25, "cost_price": 18}
    }
}

st.markdown("""
<style>
    /* Hide default Streamlit menu & footer for a clean website look */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}

    /* Page spacing */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    /* Metric values should never be cut off */
    div[data-testid="stMetricValue"] > div {
        font-size: 1.5rem;
        white-space: normal;
        overflow: visible;
        text-overflow: clip;
    }

    /* Metric labels slightly bolder */
    div[data-testid="stMetricLabel"] p {
        font-weight: 600;
    }

    /* Rounded buttons */
    div.stButton > button, div.stDownloadButton > button {
        border-radius: 8px;
        font-weight: 600;
        padding: 0.5rem 1.5rem;
    }
</style>
""", unsafe_allow_html=True)


st.header("🧾 BILLIFY")
st.caption("Smart Billing & Sales Management System")

st.sidebar.title("🧾 BILLIFY")
st.sidebar.caption("Smart Billing & Sales Management")
st.sidebar.divider()

menu = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Add Record", "View Record", "Analysis Record"]
)

st.divider()


if menu == "Dashboard":

    st.title("📊 BILLIFY DASHBOARD")
    st.caption("Business Overview and Sales Performance")

    df = pd.read_csv(DATA_PATH)

    if df.empty:

        st.info("No records available. Please add some orders first.")

    else:

        total_revenue = df["total_amount"].sum()
        total_customers = len(df)
        average_sales = df["total_amount"].mean()
        total_orders = len(df)

        category_sales = df.groupby("category")["total_amount"].sum()
        top_category = category_sales.idxmax()

        product_sales = df.groupby("product_name")["total_amount"].sum()
        top_product = product_sales.idxmax()


        st.subheader("Business Overview")
        st.caption("Key numbers of your business at a glance")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            with st.container(border=True):
                st.metric("💰 Total Revenue", "₹" + str(round(total_revenue, 2)))

        with col2:
            with st.container(border=True):
                st.metric("👥 Total Customers", total_customers)

        with col3:
            with st.container(border=True):
                st.metric("📈 Average Sales", "₹" + str(round(average_sales, 2)))

        with col4:
            with st.container(border=True):
                st.metric("🛒 Total Orders", total_orders)

        st.divider()

        st.subheader("Top Performing Category & Product")
        st.caption("Best sellers based on total sales amount")

        col5, col6 = st.columns(2)

        with col5:
            with st.container(border=True):
                st.metric("🏆 Top Category", top_category)

        with col6:
            with st.container(border=True):
                st.metric("⭐ Top Product", top_product)

        st.divider()

        st.subheader("Recent Orders")
        st.caption("Latest 5 orders placed")

        df = pd.read_csv(DATA_PATH)

        recent_orders = df.tail(5).iloc[::-1]
        st.dataframe(recent_orders, use_container_width=True, hide_index=True)



if menu == "Add Record":

    st.title("📝 ADD NEW ORDER")
    st.caption("Fill in the details below to create a new order")


    st.subheader("Customer Details")

    with st.container(border=True):

        c1, c2, c3 = st.columns(3)

        with c1:
            customer_name = st.text_input(
                "Customer Name",
                placeholder="e.g. Ansh Negi"
            )

        with c2:
            customer_city = st.selectbox(
                "Customer City",
                ["Chandigarh", "Mohali", "Zirakpur", "Panchkula", "Delhi", "Gurgaon"]
            )

        with c3:
            order_date = st.date_input("Order Date")

    st.subheader("Product Details")

    with st.container(border=True):

        p1, p2 = st.columns(2)

        with p1:
            category = st.selectbox("Select Category", list(products.keys()))

        with p2:
            product_name = st.selectbox(
                "Select Product",
                list(products[category].keys())
            )

        brand = products[category][product_name]["brand"]
        unit_price = products[category][product_name]["unit_price"]
        cost_price = products[category][product_name]["cost_price"]

        d1, d2, d3 = st.columns(3)

        with d1:
            st.metric("Brand", brand)

        with d2:
            st.metric("Unit Price", "₹" + str(unit_price))

        with d3:
            st.metric("Cost Price", "₹" + str(cost_price))

    st.subheader("Order Details")

    with st.container(border=True):

        o1, o2 = st.columns(2)

        with o1:
            order_id = st.number_input("Order ID", min_value=1, step=1)

        with o2:
            quantity = st.number_input("Quantity", min_value=1, step=1)

    amount = quantity * unit_price

    if amount > 40000:
        discount = 20
    elif amount > 30000:
        discount = 10
    elif amount > 20000:
        discount = 5
    else:
        discount = 0

    discount_amount = amount * discount / 100

    total_amount = amount - discount_amount


    st.subheader("Bill Summary")

    with st.container(border=True):

        b1, b2, b3, b4 = st.columns(4)

        with b1:
            st.metric("Original Amount", "₹" + str(amount))

        with b2:
            st.metric("Discount", str(discount) + "%")

        with b3:
            st.metric("Discount Amount", "₹" + str(discount_amount))

        with b4:
            st.metric("Total Amount", "₹" + str(round(total_amount, 2)))

    st.write("")

    if st.button("Add Order"):

        if len(customer_name.strip()) < 3 or not customer_name.replace(" ", "").isalpha():
            st.error("Please enter a valid customer name")

        elif order_date > date.today():
            st.error("Order date cannot be in the future")

        elif quantity > 15:
            st.error("Quantity cannot be more than 15")

        else:

            df = pd.read_csv(DATA_PATH)

            if order_id in df["order_id"].values:
                st.error("Order ID already exists!")

            else:

                values = (
                    customer_name,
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
                    total_amount
                )

                if df.empty:
                    new_customer_id = 1
                else:
                    new_customer_id = int(df["customer_id"].max()) + 1

                new_row = pd.DataFrame([(new_customer_id,) + values], columns=columns)
                new_row.to_csv(DATA_PATH, mode="a", header=False, index=False)

                st.success("Order Added Successfully!")



if menu == "View Record":

    st.title("📋 VIEW ORDERS")
    st.caption("Complete list of all orders stored in the CSV file")

    df = pd.read_csv(DATA_PATH)

    with st.container(border=True):
        st.metric("Total Records", len(df))

    st.subheader("All Orders")

    st.dataframe(df, use_container_width=True, hide_index=True)

    st.subheader("Export Data")
    st.caption("Download all orders as a CSV file")

    st.download_button(
        label="⬇️ Download CSV",
        data=df.to_csv(index=False),
        file_name="orders.csv",
        mime="text/csv"
    )


if menu == "Analysis Record":

    st.title("📈 SALES ANALYSIS")
    st.caption("Visual insights from your sales data")

    df = pd.read_csv(DATA_PATH)

   

    st.subheader("Category-wise Sales")
    st.caption("Total sales amount for each product category")

    with st.container(border=True):

        plt.figure(figsize=(8, 4))

        sns.barplot(
            data=df,
            x="category",
            y="total_amount",
            estimator="sum"
        )

        plt.title("Category-wise Total Amount")
        plt.xlabel("Category")
        plt.ylabel("Total Amount")

        st.pyplot(plt)

    

    st.subheader("City-wise Sales")
    st.caption("Average order amount for each customer city")

    with st.container(border=True):

        plt.figure(figsize=(8, 4))

        sns.barplot(
            data=df,
            x="customer_city",
            y="total_amount",
            estimator="mean"
        )

        plt.title("Customer City-wise Total Amount")
        plt.xlabel("Customer City")
        plt.ylabel("Total Amount")

        plt.xticks(rotation=45)

        st.pyplot(plt)

    

    st.subheader("Order Amount Distribution")
    st.caption("How order amounts are spread across all orders")

    with st.container(border=True):

        plt.figure(figsize=(8, 4))

        sns.histplot(
            data=df,
            x="total_amount",
            kde=True
        )

        plt.title("Order Amount Distribution")
        plt.xlabel("Total Amount")
        plt.ylabel("Frequency")

        st.pyplot(plt)

    

    st.subheader("Daily Sales Trend")
    st.caption("Total sales amount day by day")

    daily_sales = df.groupby("order_date")["total_amount"].sum().reset_index()

    with st.container(border=True):

        plt.figure(figsize=(8, 4))

        sns.lineplot(
            data=daily_sales,
            x="order_date",
            y="total_amount",
            marker="o"
            )

        plt.title("Daily Sales Trend")
        plt.xlabel("Order Date")
        plt.ylabel("Total Sales")
        plt.xticks(rotation=45)
        st.pyplot(plt)