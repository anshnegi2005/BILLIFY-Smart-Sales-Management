
from database.database import insert, fetch_record, create_conn
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
from datetime import date

st.set_page_config(page_title="BILLIFY | Sales Management", page_icon="🧾", layout="wide")

THEME = {
    "theme.base": "light",
    "theme.primaryColor": "#4F46E5",
    "theme.backgroundColor": "#F5F5FB",
    "theme.secondaryBackgroundColor": "#FFFFFF",
    "theme.textColor": "#1E1B3A"
}

if any(st.get_option(k) != v for k, v in THEME.items()):
    for k, v in THEME.items():
        st._config.set_option(k, v)
    st.rerun()

DATA_PATH = Path("data/orders.csv")
DATA_PATH.parent.mkdir(parents=True, exist_ok=True)

columns = [
    "customer_id", "customer_name", "customer_city", "order_date",
    "product_name", "category", "brand", "order_id", "quantity",
    "unit_price", "cost_price", "discount", "total_amount"
]

catalog = {
    "Electronics": {
        "iPhone 15": ("Apple", 60000, 52000),
        "Samsung S24": ("Samsung", 55000, 47000),
        "Sony Headphones": ("Sony", 5000, 3500),
        "Dell Laptop": ("Dell", 65000, 57000),
        "iPad": ("Apple", 40000, 34000)
    },
    "Clothing": {
        "T-Shirt": ("Nike", 1200, 700),
        "Jeans": ("Levis", 2500, 1600),
        "Shirt": ("Peter England", 1800, 1100),
        "Jacket": ("Zara", 3500, 2400),
        "Hoodie": ("Adidas", 2200, 1500)
    },
    "Footwear": {
        "Nike Shoes": ("Nike", 4000, 2800),
        "Adidas Sneakers": ("Adidas", 3500, 2500),
        "Puma Shoes": ("Puma", 3000, 2100),
        "Reebok Shoes": ("Reebok", 2800, 1900),
        "Formal Shoes": ("Bata", 2200, 1500)
    },
    "Home Appliances": {
        "Washing Machine": ("LG", 25000, 21000),
        "Refrigerator": ("Samsung", 30000, 26000),
        "Microwave": ("IFB", 12000, 9500),
        "Air Conditioner": ("Voltas", 40000, 35000),
        "Mixer Grinder": ("Philips", 4000, 2800)
    },
    "Medicine": {
        "Paracetamol": ("Dolo", 30, 20),
        "Cetirizine": ("Cipla", 25, 15),
        "Antacid": ("Digene", 120, 90),
        "Vitamin C": ("Limcee", 35, 25),
        "ORS": ("Electral", 25, 18)
    }
}

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;600;800&display=swap');
html, body, h1, h2, h3, p, label, button, input {font-family:'Manrope',sans-serif;}
#MainMenu, footer {visibility:hidden;}
.block-container {padding-top:3.5rem; max-width:1200px;}
section[data-testid="stSidebar"] {background:#1E1B4B;}
section[data-testid="stSidebar"] * {color:#EEF2FF;}
section[data-testid="stSidebar"] div[role="radiogroup"] label {width:100%; padding:.65rem .8rem; border-radius:8px;}
section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {background:#312E81;}
section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {background:#4F46E5; box-shadow:inset 4px 0 #F59E0B;}
.banner {background:#1E1B4B; padding:1.4rem 2rem 1.9rem; border-radius:12px 12px 0 0;
-webkit-mask:conic-gradient(from -45deg at bottom,#0000,#000 1deg 89deg,#0000 90deg) 50%/20px 100%;
mask:conic-gradient(from -45deg at bottom,#0000,#000 1deg 89deg,#0000 90deg) 50%/20px 100%;}
.banner h1 {color:#fff; margin:0; padding:0; font-weight:800;}
.banner p {color:#C7D2FE; margin:.2rem 0 0;}
div[data-testid="stVerticalBlockBorderWrapper"] {background:#fff; border-radius:12px;}
div[data-testid="stMetric"] {border-left:4px solid #F59E0B; padding-left:.8rem;}
div[data-testid="stMetricValue"] > div {font-size:1.5rem; white-space:normal; font-weight:800;}
div.stButton > button, div.stDownloadButton > button {background:#4F46E5; color:#fff; border:none; border-radius:8px; padding:.6rem 2rem;}
div.stButton > button:hover, div.stDownloadButton > button:hover {background:#1E1B4B; color:#fff;}
.receipt {max-width:420px; margin:auto; background:#fff; color:#1E1B3A; padding:1.2rem 1.5rem;
border:1px solid #DDDCF0; border-top:6px solid #1E1B4B; font-variant-numeric:tabular-nums;}
.receipt div {display:flex; justify-content:space-between; padding:.3rem 0;}
.receipt .total {border-top:2px dashed #A5B4FC; margin-top:.5rem; padding-top:.7rem; font-size:1.4rem; font-weight:800;}
</style>
<div class="banner"><h1>🧾 BILLIFY</h1><p>Smart Billing &amp; Sales Management System</p></div>
""", unsafe_allow_html=True)

st.sidebar.title("🧾 BILLIFY")
st.sidebar.caption("Smart Billing & Sales Management")
st.sidebar.divider()

menu = st.sidebar.radio("Navigation", ["Dashboard", "Add Record", "View Record", "Analysis Record"])

money = {
    c: st.column_config.NumberColumn(format="₹%.2f")
    for c in ["unit_price", "cost_price", "total_amount"]
}


def load_df():
    df = pd.DataFrame(fetch_record(), columns=columns).sort_values("customer_id")
    return df.drop(columns="customer_id")


def next_order_id():
    return max((int(r[7]) for r in fetch_record()), default=0) + 1


def table(data):
    st.dataframe(data, width="stretch", hide_index=True, column_config=money)


def card(column, label, value):
    with column, st.container(border=True):
        st.metric(label, value)


if menu == "Dashboard":
    st.title("📊 Dashboard")
    st.caption("Business overview and sales performance")
    df = load_df()

    if df.empty:
        st.info("No records available. Please add some orders first.")
    else:
        c = st.columns(4)
        card(c[0], "💰 Total Revenue", f"₹{round(df['total_amount'].sum(), 2):,}")
        card(c[1], "👥 Total Customers", len(df))
        card(c[2], "📈 Average Sales", f"₹{round(df['total_amount'].mean(), 2):,}")
        card(c[3], "🛒 Total Orders", len(df))

        c = st.columns(2)
        card(c[0], "🏆 Top Category", df.groupby("category")["total_amount"].sum().idxmax())
        card(c[1], "⭐ Top Product", df.groupby("product_name")["total_amount"].sum().idxmax())

        st.subheader("Recent Orders")
        table(df.tail(5).iloc[::-1])


if menu == "Add Record":
    st.title("📝 Add New Order")
    st.caption("Fill in the details below to create a new order")
    left, right = st.columns([3, 2], gap="large")

    with left:
        st.subheader("Customer Details")
        with st.container(border=True):
            customer_name = st.text_input("Customer Name", placeholder="e.g. Ansh Negi")
            c1, c2 = st.columns(2)

            customer_city = c1.selectbox(
                "Customer City",
                ["Chandigarh", "Mohali", "Zirakpur", "Panchkula", "Delhi", "Gurgaon"]
            )

            order_date = c2.date_input(
                "Order Date",
                value=date.today(),
                min_value=date.today(),
                max_value=date.today()
            )

        st.subheader("Product & Order")
        with st.container(border=True):
            p1, p2 = st.columns(2)
            category = p1.selectbox("Select Category", list(catalog))
            product_name = p2.selectbox("Select Product", list(catalog[category]))
            brand, unit_price, cost_price = catalog[category][product_name]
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
    order_id = next_order_id()

    with right:
        st.subheader("Bill Summary")

        if "success" in st.session_state:
            st.success(st.session_state.pop("success"))

        st.markdown(f"""
        <div class="receipt">
            <div><span>Order ID</span><span>#{order_id}</span></div>
            <div><b>{product_name}</b><span>{brand}</span></div>
            <div><span>Unit price</span><span>₹{unit_price:,}</span></div>
            <div><span>Cost price</span><span>₹{cost_price:,}</span></div>
            <div><span>Quantity</span><span>{quantity}</span></div>
            <div><span>Original amount</span><span>₹{amount:,}</span></div>
            <div><span>Discount ({discount}%)</span><span>- ₹{discount_amount:,.2f}</span></div>
            <div class="total"><span>Total</span><span>₹{total_amount:,.2f}</span></div>
        </div>
        """, unsafe_allow_html=True)

        st.write("")
        add = st.button("Add Order", width="stretch")

    if add:
        if len(customer_name.strip()) < 3 or not customer_name.replace(" ", "").isalpha():
            st.error("Please enter a valid customer name")
        elif order_date != date.today():
            st.error("Order date must be today")
        elif quantity > 15:
            st.error("Quantity cannot be more than 15")
        else:
            order_id = next_order_id()

            insert((
                customer_name, customer_city, order_date, product_name,
                category, brand, order_id, quantity, unit_price,
                cost_price, discount, total_amount
            ))

            load_df().to_csv(DATA_PATH, index=False)
            st.session_state["success"] = f"Order #{order_id} Added Successfully!"
            st.rerun()


if menu == "View Record":
    st.title("📋 View Orders")
    st.caption("Complete list of all orders stored in the database")

    df = load_df()

    card(st.container(), "Total Records", len(df))
    table(df)

    st.write("")

    if st.button("🗑️ Delete All Records", width="stretch"):
        st.session_state["confirm_delete"] = True

    if st.session_state.get("confirm_delete", False):
        st.warning("Are you sure you want to delete all records? This action cannot be undone.")

        col1, col2 = st.columns(2)

        if col1.button("Yes, Delete All", type="primary", width="stretch"):
            mydb = create_conn()
            cursor = mydb.cursor()

            cursor.execute("DELETE FROM orders")
            mydb.commit()

            cursor.close()
            mydb.close()

            if DATA_PATH.exists():
                DATA_PATH.unlink()

            st.session_state["confirm_delete"] = False
            st.success("All records deleted successfully!")
            st.rerun()

        if col2.button("Cancel", width="stretch"):
            st.session_state["confirm_delete"] = False
            st.rerun()

    st.write("")

    st.download_button(
        "⬇️ Download CSV",
        df.to_csv(index=False),
        "orders.csv",
        "text/csv"
    )


if menu == "Analysis Record":
    st.title("📈 Sales Analysis")
    st.caption("Visual insights from your sales data")

    df = load_df()

    if df.empty:
        st.info("No records available. Please add some orders first.")
        st.stop()

    df["total_amount"] = df["total_amount"].astype(float)
    df["order_date"] = pd.to_datetime(df["order_date"])

    colors = ["#4F46E5", "#F59E0B", "#06B6D4", "#EC4899", "#10B981"]

    def show(column, title, fig):
        fig.update_layout(
            height=360,
            margin=dict(l=10, r=40, t=10, b=10),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        with column, st.container(border=True):
            st.subheader(title)
            st.plotly_chart(fig, width="stretch")

    left, right = st.columns(2)

    data = df.groupby("category", as_index=False)["total_amount"].sum()

    fig = px.pie(
        data,
        names="category",
        values="total_amount",
        hole=0.65,
        color_discrete_sequence=colors
    )

    fig.update_traces(
        textinfo="percent",
        hovertemplate="%{label}<br>₹%{value:,.0f}<extra></extra>"
    )

    fig.add_annotation(
        text=f"<b>₹{df['total_amount'].sum():,.0f}</b><br>Total",
        showarrow=False,
        font_size=16
    )

    fig.update_layout(legend=dict(orientation="h"))
    show(left, "Category-wise sales", fig)

    data = df.groupby(
        "customer_city",
        as_index=False
    )["total_amount"].mean().sort_values("total_amount")

    fig = px.bar(
        data,
        x="total_amount",
        y="customer_city",
        orientation="h",
        color_discrete_sequence=colors,
        labels={"total_amount": "Average order (₹)", "customer_city": ""}
    )

    fig.update_traces(
        texttemplate="₹%{x:,.0f}",
        textposition="outside",
        cliponaxis=False
    )

    show(right, "Average order by city", fig)

    data = df.groupby("order_date", as_index=False)["total_amount"].sum()

    fig = px.bar(
        data,
        x="order_date",
        y="total_amount",
        color_discrete_sequence=colors,
        labels={"order_date": "", "total_amount": "Total sales (₹)"}
    )

    fig.add_scatter(
        x=data["order_date"],
        y=data["total_amount"],
        mode="lines+markers",
        line=dict(color="#F59E0B", width=3),
        showlegend=False,
        hoverinfo="skip"
    )

    fig.update_xaxes(
        tickformat="%d %b",
        dtick=86400000 if len(data) < 10 else None
    )

    show(st.container(), "Daily sales trend", fig)

    names = ["Up to ₹1k", "₹1k–10k", "₹10k–30k", "₹30k–60k", "Above ₹60k"]

    bins = pd.cut(
        df["total_amount"],
        [0, 1000, 10000, 30000, 60000, float("inf")],
        labels=names
    )

    data = bins.value_counts(sort=False).rename_axis("range").reset_index(name="orders")

    fig = px.bar(
        data,
        x="range",
        y="orders",
        text="orders",
        color_discrete_sequence=colors,
        labels={"range": "", "orders": "Orders"}
    )

    fig.update_traces(
        textposition="outside",
        cliponaxis=False
    )

    show(st.container(), "Orders by amount range", fig)
