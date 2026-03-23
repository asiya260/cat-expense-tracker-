import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

st.set_page_config(page_title="Cat Expense Tracker", layout="centered")

st.title("🐱 Cat Care Expense Predictor & Tracker")

# -------------------------------
# Sample Dataset (for ML training)
# -------------------------------
data = {
    "rice": [200, 250, 180, 300, 220],
    "cat_food": [300, 350, 280, 400, 320],
    "vet": [0, 500, 0, 300, 0],
    "cats": [1, 1, 2, 2, 3],
    "total": [500, 1100, 460, 1000, 540]
}

df = pd.DataFrame(data)

X = df[["rice", "cat_food", "vet", "cats"]]
y = df["total"]

model = LinearRegression()
model.fit(X, y)

# -------------------------------
# SESSION STATE
# -------------------------------
if "expenses" not in st.session_state:
    st.session_state.expenses = []

# -------------------------------
# ADD EXPENSE BOX
# -------------------------------
st.subheader("➕ Add Expense")

item = st.text_input("Item Name (Rice, Fish, etc)")
price = st.number_input("Price", min_value=0)

if st.button("Add"):
    if item:
        st.session_state.expenses.append((item, price))

# -------------------------------
# DISPLAY EXPENSES
# -------------------------------
st.subheader("📋 Expense List")

total_expense = 0

for i, (item, price) in enumerate(st.session_state.expenses):
    st.write(f"🐾 {item} - ₹{price}")
    total_expense += price

st.write(f"### 💰 Total: ₹{total_expense}")

# -------------------------------
# BUDGET TRACKER
# -------------------------------
st.subheader("💳 Budget Tracker")

budget = st.number_input("Enter Monthly Budget", min_value=0)

if budget > 0:
    st.write(f"Money Used: ₹{total_expense}")
    st.write(f"Money Left: ₹{budget - total_expense}")

# -------------------------------
# REMINDER BOX
# -------------------------------
st.subheader("⏰ Reminder Box")

reminder = st.text_input("Add Reminder")

if "reminders" not in st.session_state:
    st.session_state.reminders = []

if st.button("Add Reminder"):
    if reminder:
        st.session_state.reminders.append(reminder)

for r in st.session_state.reminders:
    st.write(f"🔔 {r}")

# -------------------------------
# MONTHLY GRAPH
# -------------------------------
st.subheader("📊 Monthly Expense Graph")

months = ["Jan", "Feb", "Mar", "Apr", "May"]
monthly_expense = [500, 1100, 460, 1000, 540]

fig, ax = plt.subplots()
ax.plot(months, monthly_expense, marker='o')
ax.set_xlabel("Month")
ax.set_ylabel("Expense")
ax.set_title("Monthly Cat Expenses")

st.pyplot(fig)

# -------------------------------
# PREDICTION (MLR)
# -------------------------------
st.subheader("🤖 Predict Next Month Expense")

rice = st.number_input("Rice Cost", min_value=0)
cat_food = st.number_input("Cat Food Cost", min_value=0)
vet = st.number_input("Vet Expense", min_value=0)
cats = st.number_input("Number of Cats", min_value=1)

if st.button("Predict Expense"):
    prediction = model.predict([[rice, cat_food, vet, cats]])
    st.success(f"🐱 Predicted Next Month Expense: ₹{int(prediction[0])}")