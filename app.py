import streamlit as st
import pandas as pd
import plotly.express as px
import html

from pathlib import Path
from datetime import date

from database.database import (
    setup_database,
    insert,
    fetch_record,
    delete_records
)

st.set_page_config(
    page_title="BILLIFY | Sales Management",
    page_icon="🧾",
    layout="wide"
)

setup_database()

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
    "customer_id",
    "customer_name",
    "phone_number",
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
    "total_amount",
    "color",
    "size"
]

catalog = {
    "Electronics": {
        "iPhone": {
            "iPhone 15": ("Apple", 60000, 52000),
            "iPhone 16": ("Apple", 75000, 65000),
            "iPhone 17": ("Apple", 85000, 75000),
            "iPhone 18": ("Apple", 95000, 85000)
        },
        "Samsung": {
            "Galaxy S24": ("Samsung", 55000, 47000),
            "Galaxy S25": ("Samsung", 70000, 60000),
            "Galaxy S26": ("Samsung", 80000, 70000),
            "Galaxy A56": ("Samsung", 40000, 32000)
        },
        "Sony": {
            "Headphones": ("Sony", 5000, 3500),
            "Earbuds": ("Sony", 8000, 6000),
            "Bluetooth Speaker": ("Sony", 12000, 9500),
            "Smart TV": ("Sony", 45000, 38000)
        },
        "Dell Laptop": {
            "Inspiron 15": ("Dell", 45000, 38000),
            "Vostro 15": ("Dell", 55000, 47000),
            "XPS 13": ("Dell", 120000, 105000),
            "G15": ("Dell", 85000, 72000)
        },
        "iPad": {
            "iPad 11": ("Apple", 35000, 29000),
            "iPad Air": ("Apple", 60000, 52000),
            "iPad Pro": ("Apple", 100000, 88000),
            "iPad Mini": ("Apple", 50000, 42000)
        }
    },
    "Clothing": {
        "T-Shirt": {
            "Nike": ("Nike", 1500, 900),
            "Adidas": ("Adidas", 1600, 1000),
            "Puma": ("Puma", 1200, 700),
            "H&M": ("H&M", 1000, 600),
            "Zara": ("Zara", 1800, 1100)
        },
        "Jeans": {
            "Levis": ("Levis", 2500, 1600),
            "Wrangler": ("Wrangler", 2200, 1400),
            "Lee": ("Lee", 2000, 1300),
            "Spykar": ("Spykar", 2800, 1800),
            "Zara": ("Zara", 3000, 2000)
        },
        "Shirt": {
            "Peter England": ("Peter England", 1800, 1100),
            "Louis Philippe": ("Louis Philippe", 2500, 1700),
            "Van Heusen": ("Van Heusen", 2200, 1400),
            "Allen Solly": ("Allen Solly", 2000, 1200)
        },
        "Jacket": {
            "Zara": ("Zara", 3500, 2400),
            "Nike": ("Nike", 4500, 3200),
            "Adidas": ("Adidas", 4000, 2800),
            "Puma": ("Puma", 3800, 2600)
        },
        "Hoodie": {
            "Adidas": ("Adidas", 2200, 1500),
            "Nike": ("Nike", 2800, 1900),
            "Puma": ("Puma", 2000, 1300),
            "H&M": ("H&M", 1800, 1100)
        }
    },
    "Footwear": {
        "Nike Shoes": {
            "Air Force 1": ("Nike", 8500, 6500),
            "Air Max 90": ("Nike", 12000, 9500),
            "Air Jordan 1": ("Nike", 15000, 12000),
            "Pegasus 41": ("Nike", 10000, 7800),
            "Revolution 7": ("Nike", 4500, 3000)
        },
        "Adidas Sneakers": {
            "Superstar": ("Adidas", 8000, 6000),
            "Samba": ("Adidas", 9500, 7200),
            "Ultraboost": ("Adidas", 16000, 13000),
            "Stan Smith": ("Adidas", 7500, 5500),
            "Duramo": ("Adidas", 4000, 2700)
        },
        "Puma Shoes": {
            "Suede Classic": ("Puma", 6000, 4500),
            "RS-X": ("Puma", 9000, 7000),
            "Velocity Nitro": ("Puma", 8500, 6500),
            "Smash": ("Puma", 4000, 2700),
            "Carina": ("Puma", 5500, 4000)
        },
        "Reebok Shoes": {
            "Classic Leather": ("Reebok", 6500, 4800),
            "Club C 85": ("Reebok", 7000, 5200),
            "Zig Dynamica": ("Reebok", 5500, 4000),
            "Floatride": ("Reebok", 7500, 5500),
            "Royal Glide": ("Reebok", 3500, 2200)
        },
        "Formal Shoes": {
            "Bata": ("Bata", 2200, 1500),
            "Hush Puppies": ("Hush Puppies", 3500, 2400),
            "Clarks": ("Clarks", 5000, 3600),
            "Red Tape": ("Red Tape", 2800, 1900),
            "Woodland": ("Woodland", 3200, 2200)
        }
    },
    "Home Appliances": {
        "Washing Machine": {
            "LG": ("LG", 25000, 21000),
            "Samsung": ("Samsung", 28000, 23000),
            "Whirlpool": ("Whirlpool", 22000, 18000),
            "Bosch": ("Bosch", 32000, 27000)
        },
        "Refrigerator": {
            "Samsung": ("Samsung", 30000, 26000),
            "LG": ("LG", 35000, 29000),
            "Haier": ("Haier", 24000, 19000),
            "Godrej": ("Godrej", 22000, 18000)
        },
        "Microwave": {
            "IFB": ("IFB", 12000, 9500),
            "LG": ("LG", 15000, 12000),
            "Samsung": ("Samsung", 14000, 11000),
            "Panasonic": ("Panasonic", 11000, 8500)
        },
        "Air Conditioner": {
            "Voltas": ("Voltas", 40000, 35000),
            "Daikin": ("Daikin", 45000, 39000),
            "LG": ("LG", 42000, 36000),
            "Blue Star": ("Blue Star", 38000, 32000)
        },
        "Mixer Grinder": {
            "Philips": ("Philips", 4000, 2800),
            "Bajaj": ("Bajaj", 3000, 2000),
            "Prestige": ("Prestige", 3500, 2400),
            "Butterfly": ("Butterfly", 2500, 1700)
        }
    },
    "Medicine": {
        "Paracetamol": {
            "Dolo": ("Dolo", 30, 20)
        },
        "Cetirizine": {
            "Cipla": ("Cipla", 25, 15)
        },
        "Antacid": {
            "Digene": ("Digene", 120, 90)
        },
        "Vitamin C": {
            "Limcee": ("Limcee", 35, 25)
        },
        "ORS": {
            "Electral": ("Electral", 25, 18)
        }
    }
}

iphone_colors = ["Black", "White", "Gold", "Purple"]

phone_colors = [
    "Black", "White", "Blue", "Pink",
    "Green", "Silver", "Gold", "Purple",
    "Grey", "Red", "Titanium"
]

clothing_colors = [
    "Black", "White", "Blue", "Red",
    "Green", "Grey", "Yellow", "Pink",
    "Brown", "Beige", "Navy Blue", "Purple"
]

shoe_colors = [
    "Black", "White", "Red", "Blue",
    "Grey", "Brown", "Green", "Beige",
    "Black & White", "White & Blue"
]

appliance_colors = [
    "White", "Black", "Silver", "Grey",
    "Blue", "Red", "Stainless Steel"
]

clothing_sizes = [
    "XS", "S", "M", "L", "XL", "XXL", "XXXL"
]

jeans_sizes = [
    "26", "28", "30", "32",
    "34", "36", "38", "40", "42"
]

shoe_sizes = [
    "UK 5", "UK 6", "UK 7", "UK 8",
    "UK 9", "UK 10", "UK 11", "UK 12"
]

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;600;800&display=swap');

html, body, h1, h2, h3, p, label, button, input {
    font-family: 'Manrope', sans-serif;
}

#MainMenu, footer {
    visibility: hidden;
}

.block-container {
    padding-top: 2rem;
    max-width: 1400px;
}

section[data-testid="stSidebar"] {
    background: #1E1B4B;
}

section[data-testid="stSidebar"] * {
    color: #EEF2FF;
}

section[data-testid="stSidebar"] label {
    padding: 8px;
    border-radius: 8px;
}

section[data-testid="stSidebar"] label:hover {
    background: #312E81;
}

.banner {
    background: linear-gradient(120deg, #1E1B4B, #4F46E5);
    padding: 25px;
    border-radius: 15px;
    margin-bottom: 20px;
}

.banner h1 {
    color: white;
    margin: 0;
}

.banner p {
    color: #C7D2FE;
    margin: 5px 0 0;
}

div[data-testid="stMetric"] {
    border-left: 4px solid #F59E0B;
    padding-left: 12px;
}

div.stButton > button {
    background: #4F46E5;
    color: white;
    border: none;
    border-radius: 8px;
}

div.stButton > button:hover {
    background: #1E1B4B;
    color: white;
}

/* Dono cards same height par */
.st-key-form_card,
.st-key-bill_card {
    background: white;
    border-radius: 14px;
    padding: 20px;
}

/* Add Order button hamesha card ke bottom par */
.st-key-bill_card .st-key-add_order {
    margin-top: auto;
}

.receipt {
    color: #1E1B3A;
    border: 1px solid #DDDCF0;
    border-top: 5px solid #4F46E5;
    border-radius: 12px;
    padding: 16px 18px;
    box-sizing: border-box;
}

.receipt h2 {
    text-align: center;
    color: #4F46E5;
    margin: 0 0 8px 0;
    padding: 0;
    font-size: 22px;
}

.receipt div {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 4px 0;
    gap: 12px;
    font-size: 13px;
}

.receipt div span {
    color: #64748B;
}

.receipt div b {
    color: #1E1B3A;
    text-align: right;
    overflow-wrap: anywhere;
}

/* Customer aur product details 2 columns mein */
.receipt .grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 2px 18px;
    padding: 0;
}

.receipt .grid div {
    flex-direction: column;
    align-items: flex-start;
    gap: 0;
}

.receipt .grid div b {
    text-align: left;
}

.receipt hr {
    border: none;
    border-top: 1px dashed #D1D5DB;
    margin: 7px 0;
}

.receipt .total {
    border-top: 2px dashed #A5B4FC;
    margin-top: 8px;
    padding-top: 10px;
    font-size: 21px;
    font-weight: 800;
    color: #4F46E5;
}

.receipt .total span {
    color: #4F46E5;
    font-weight: 800;
}

@media (max-width: 768px) {
    .receipt {
        padding: 14px;
    }
}
</style>

<div class="banner">
    <h1>🧾 BILLIFY</h1>
    <p>Smart Billing & Sales Management System</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.title("🧾 BILLIFY")
st.sidebar.caption("Smart Billing & Sales Management")
st.sidebar.divider()

menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Add Record",
        "View Record",
        "Analysis Record"
    ]
)


def load_df():
    df = pd.DataFrame(
        fetch_record(),
        columns=columns
    )
    return df.drop(columns="customer_id")


def next_order_id():
    records = fetch_record()
    return max((int(r[8]) for r in records), default=0) + 1


money = {
    c: st.column_config.NumberColumn(format="₹%.2f")
    for c in [
        "unit_price",
        "cost_price",
        "total_amount"
    ]
}


def table(data):
    st.dataframe(
        data,
        width="stretch",
        hide_index=True,
        column_config=money
    )


def card(column, label, value):
    with column, st.container(border=True):
        st.metric(label, value)


if menu == "Dashboard":

    st.title("📊 Dashboard")
    st.caption("Business overview and sales performance")

    df = load_df()

    if df.empty:
        st.info("No records available. Add an order first.")

    else:
        c = st.columns(4)

        card(c[0], "💰 Total Revenue", f"₹{df['total_amount'].sum():,.2f}")
        card(c[1], "👥 Total Customers", df["customer_name"].nunique())
        card(c[2], "📈 Average Sales", f"₹{df['total_amount'].mean():,.2f}")
        card(c[3], "🛒 Total Orders", len(df))

        c = st.columns(2)

        card(
            c[0],
            "🏆 Top Category",
            df.groupby("category")["total_amount"].sum().idxmax()
        )

        card(
            c[1],
            "⭐ Top Product",
            df.groupby("product_name")["total_amount"].sum().idxmax()
        )

        st.subheader("Recent Orders")
        table(df.tail(5).iloc[::-1])


if menu == "Add Record":

    st.title("📝 Add New Order")
    st.caption("Create orders and preview the bill instantly")

    left, right = st.columns(
        [1, 1],
        gap="large"
    )

    with left, st.container(border=True, height="stretch", key="form_card"):

        st.subheader("👤 Customer Details")

        customer_name = st.text_input(
            "Customer Name",
            placeholder="Enter customer name"
        )

        phone_number = st.text_input(
            "Phone Number",
            placeholder="Enter 10-digit phone number"
        )

        c1, c2 = st.columns(2)

        customer_city = c1.selectbox(
            "Customer City",
            [
                "Chandigarh",
                "Mohali",
                "Zirakpur",
                "Panchkula",
                "Patiala",
                "Delhi",
                "Gurgaon",
                "Ludhiana",
                "Ambala",
                "Solan"
            ]
        )

        order_date = c2.date_input(
            "Order Date",
            value=date.today(),
            min_value=date.today(),
            max_value=date.today()
        )

        st.divider()
        st.subheader("🛍️ Product & Order")

        p1, p2 = st.columns(2)

        category = p1.selectbox(
            "Select Category",
            list(catalog)
        )

        product = p2.selectbox(
            "Select Product",
            list(catalog[category])
        )

        model = st.selectbox(
            "Select Brand / Model",
            list(catalog[category][product])
        )

        brand, unit_price, cost_price = (
            catalog[category][product][model]
        )

        product_name = f"{product} - {model}"

        color = "N/A"
        size = None

        if category == "Electronics":

            if product == "iPhone":
                color = st.selectbox(
                    "Select Color",
                    iphone_colors
                )
            else:
                color = st.selectbox(
                    "Select Color",
                    phone_colors
                )

        elif category == "Clothing":

            c1, c2 = st.columns(2)

            color = c1.selectbox(
                "Select Color",
                clothing_colors
            )

            if product == "Jeans":
                size = c2.selectbox(
                    "Select Waist Size",
                    jeans_sizes
                )
            else:
                size = c2.selectbox(
                    "Select Size",
                    clothing_sizes
                )

        elif category == "Footwear":

            c1, c2 = st.columns(2)

            color = c1.selectbox(
                "Select Color",
                shoe_colors
            )

            size = c2.selectbox(
                "Select Shoe Size",
                shoe_sizes
            )

        elif category == "Home Appliances":

            color = st.selectbox(
                "Select Color",
                appliance_colors
            )

        quantity = st.number_input(
            "Quantity",
            min_value=1,
            step=1
        )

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

    with right, st.container(border=True, height="stretch", key="bill_card"):

        st.subheader("🧾 Bill Summary")
        st.caption(f"Order Preview | #{order_id}")

        size_row = ""

        if category in ["Clothing", "Footwear"]:
            size_row = f"""
                <div>
                    <span>Size</span>
                    <b>{html.escape(str(size))}</b>
                </div>
            """

        st.html(f"""
        <div class="receipt">
            <h2>🧾 BILLIFY</h2>

            <div class="grid">
                <div><span>Order ID</span><b>#{order_id}</b></div>
                <div><span>Date</span><b>{order_date}</b></div>
                <div><span>Customer</span><b>{html.escape(customer_name or "Customer")}</b></div>
                <div><span>Phone</span><b>{html.escape(phone_number or "Not Provided")}</b></div>
                <div><span>City</span><b>{html.escape(customer_city)}</b></div>
            </div>

            <hr>

            <div class="grid">
                <div><span>Category</span><b>{html.escape(category)}</b></div>
                <div><span>Brand</span><b>{html.escape(brand)}</b></div>
                <div><span>Product</span><b>{html.escape(product_name)}</b></div>
                <div><span>Color</span><b>{html.escape(color)}</b></div>
                {size_row}
            </div>

            <hr>

            <div>
                <span>Unit Price</span>
                <b>₹{unit_price:,}</b>
            </div>

            <div>
                <span>Cost Price</span>
                <b>₹{cost_price:,}</b>
            </div>

            <div>
                <span>Quantity</span>
                <b>{quantity}</b>
            </div>

            <div>
                <span>Original Amount</span>
                <b>₹{amount:,.2f}</b>
            </div>

            <div>
                <span>Discount ({discount}%)</span>
                <b>- ₹{discount_amount:,.2f}</b>
            </div>

            <div class="total">
                <span>Total</span>
                <span>₹{total_amount:,.2f}</span>
            </div>
        </div>
        """)

        if "order_msg" in st.session_state:
            st.success(st.session_state.pop("order_msg"))

        add = st.button(
            "🛒 Add Order",
            width="stretch",
            type="primary",
            key="add_order"
        )

    if add:

        if (
            len(phone_number) != 10
            or not phone_number.isdigit()
            or phone_number[0] not in "6789"
        ):
            st.error("Enter a valid phone number")

        elif (
            len(customer_name.strip()) < 3
            or not customer_name.replace(" ", "").isalpha()
        ):
            st.error("Please enter a valid customer name")

        elif order_date != date.today():
            st.error("Order date must be today")

        elif quantity > 15:
            st.error("Quantity cannot be more than 15")

        else:

            insert((
                customer_name.strip(),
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
            ))

            load_df().to_csv(
                DATA_PATH,
                index=False
            )

            st.session_state["order_msg"] = (
                f"Order #{order_id} Added Successfully!"
            )
            st.rerun()


if menu == "View Record":

    st.title("📋 View Orders")
    st.caption("Complete list of orders stored in the database")

    df = load_df()

    st.metric("Total Records", len(df))

    table(df)

    st.write("")

    if st.button(
        "🗑️ Delete All Records",
        width="stretch"
    ):
        st.session_state["confirm_delete"] = True

    if st.session_state.get("confirm_delete", False):

        st.warning(
            "Are you sure you want to delete all records? "
            "This action cannot be undone."
        )

        col1, col2 = st.columns(2)

        if col1.button(
            "Yes, Delete All",
            type="primary",
            width="stretch"
        ):

            delete_records()

            if DATA_PATH.exists():
                DATA_PATH.unlink()

            st.session_state["confirm_delete"] = False
            st.rerun()

        if col2.button(
            "Cancel",
            width="stretch"
        ):

            st.session_state["confirm_delete"] = False
            st.rerun()

    st.write("")

    st.download_button(
        "⬇️ Download CSV",
        df.to_csv(index=False),
        "orders.csv",
        "text/csv",
        width="stretch"
    )


if menu == "Analysis Record":

    st.title("📈 Sales Analysis")
    st.caption("Visual insights from your sales data")

    df = load_df()

    if df.empty:
        st.info("No records available. Add an order first.")
        st.stop()

    df["total_amount"] = df["total_amount"].astype(float)
    df["order_date"] = pd.to_datetime(df["order_date"])

    colors = [
        "#4F46E5",
        "#F59E0B",
        "#06B6D4",
        "#EC4899",
        "#10B981"
    ]

    def show(column, title, fig):

        fig.update_layout(
            height=360,
            margin=dict(l=10, r=40, t=10, b=10),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        with column, st.container(border=True):
            st.subheader(title)

            st.plotly_chart(
                fig,
                width="stretch"
            )

    left, right = st.columns(2)

    data = df.groupby(
        "category",
        as_index=False
    )["total_amount"].sum()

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

    fig.update_layout(
        legend=dict(orientation="h")
    )

    show(left, "Category-wise Sales", fig)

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
        labels={
            "total_amount": "Average Order (₹)",
            "customer_city": ""
        }
    )

    fig.update_traces(
        texttemplate="₹%{x:,.0f}",
        textposition="outside",
        cliponaxis=False
    )

    show(right, "Average Order by City", fig)

    data = df.groupby(
        "order_date",
        as_index=False
    )["total_amount"].sum()

    fig = px.bar(
        data,
        x="order_date",
        y="total_amount",
        color_discrete_sequence=colors,
        labels={
            "order_date": "",
            "total_amount": "Total Sales (₹)"
        }
    )

    fig.add_scatter(
        x=data["order_date"],
        y=data["total_amount"],
        mode="lines+markers",
        line=dict(
            color="#F59E0B",
            width=3
        ),
        showlegend=False
    )

    show(st.container(), "Daily Sales Trend", fig)

    names = [
        "Up to ₹1k",
        "₹1k–10k",
        "₹10k–30k",
        "₹30k–60k",
        "Above ₹60k"
    ]

    bins = pd.cut(
        df["total_amount"],
        [0, 1000, 10000, 30000, 60000, float("inf")],
        labels=names
    )

    data = bins.value_counts(
        sort=False
    ).rename_axis("range").reset_index(name="orders")

    fig = px.bar(
        data,
        x="range",
        y="orders",
        text="orders",
        color_discrete_sequence=colors,
        labels={
            "range": "",
            "orders": "Orders"
        }
    )

    fig.update_traces(
        textposition="outside",
        cliponaxis=False
    )

    show(st.container(), "Orders by Amount Range", fig)

    data = df.groupby(
        "brand",
        as_index=False
    )["total_amount"].sum().sort_values(
        "total_amount",
        ascending=False
    )

    fig = px.bar(
        data,
        x="brand",
        y="total_amount",
        color_discrete_sequence=colors,
        labels={
            "brand": "Brand",
            "total_amount": "Revenue (₹)"
        }
    )

    show(st.container(), "Brand-wise Sales", fig)
