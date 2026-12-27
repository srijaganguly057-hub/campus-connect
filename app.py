
import streamlit as st
import json
import os
from datetime import date

# -------------------------------
# PAGE CONFIGURATION
# -------------------------------

st.set_page_config(
    page_title="Campus Connect",
    page_icon="🎓",
    layout="wide"
)

DATA_FILE = "campus_data.json"


# -------------------------------
# DATA STORAGE
# -------------------------------

def load_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as file:
                data = json.load(file)
                return data
        except (json.JSONDecodeError, OSError):
            return {"lost": [], "found": []}

    return {"lost": [], "found": []}


def save_data():
    with open(DATA_FILE, "w") as file:
        json.dump(st.session_state["items"], file, indent=4)


if "items" not in st.session_state:
    st.session_state["items"] = load_data()


# -------------------------------
# WEBSITE HEADER
# -------------------------------

st.title("🎓 CAMPUS CONNECT")
st.subheader("A smarter way to find what you have lost.")
st.write(
    "Welcome to your campus lost and found portal!"
)

st.divider()


# -------------------------------
# SIDEBAR NAVIGATION
# -------------------------------

st.sidebar.title("Campus Connect")
st.sidebar.write("Navigation")

page = st.sidebar.radio(
    "Select a section:",
    [
        "Home",
        "Report Lost Item",
        "Report Found Item",
        "Browse Items",
        "About"
    ]
)


# -------------------------------
# HOME PAGE
# -------------------------------

if page == "Home":

    st.header("Welcome to Campus Connect!")

    st.write(
        "Lost something on campus? Found something "
        "that belongs to someone else? We can help!"
    )

    lost_count = len(st.session_state["items"]["lost"])
    found_count = len(st.session_state["items"]["found"])

    col1, col2 = st.columns(2)

    col1.metric("Lost Items Reported", lost_count)
    col2.metric("Found Items Reported", found_count)

    st.divider()

    st.subheader("How can we help you?")

    col1, col2 = st.columns(2)

    with col1:
        st.write("### 🔍 Lost Something?")
        st.write("Report an item that you have misplaced.")

    with col2:
        st.write("### 📦 Found Something?")
        st.write("Help someone recover their belongings.")

    st.info("Use the sidebar to explore the website.")


# -------------------------------
# REPORT LOST ITEM
# -------------------------------

elif page == "Report Lost Item":

    st.header("🔍 Report a Lost Item")

    st.write("Enter the details of your missing item.")

    with st.form("lost_form"):

        item_name = st.text_input("Item Name")

        category = st.selectbox(
            "Category",
            [
                "Electronics",
                "Documents",
                "Books",
                "Bags",
                "Accessories",
                "Other"
            ]
        )

        location = st.text_input(
            "Where did you lose the item?"
        )

        item_date = st.date_input(
            "Date Lost",
            value=date.today()
        )

        description = st.text_area(
            "Description of the Item"
        )

        contact = st.text_input(
            "Your Contact Information"
        )

        submit = st.form_submit_button(
            "Submit Lost Item Report"
        )

        if submit:

            if item_name and location and contact:

                report = {
                    "name": item_name,
                    "category": category,
                    "location": location,
                    "date": str(item_date),
                    "description": description,
                    "contact": contact,
                    "status": "Pending"
                }

                st.session_state["items"]["lost"].append(report)

                save_data()

                st.success(
                    "Your lost item has been reported successfully!"
                )

            else:
                st.warning(
                    "Please fill in Item Name, Location and Contact."
                )


# -------------------------------
# REPORT FOUND ITEM
# -------------------------------

elif page == "Report Found Item":

    st.header("📦 Report a Found Item")

    st.write("Enter the details of the item you found.")

    with st.form("found_form"):

        item_name = st.text_input("Item Name")

        category = st.selectbox(
            "Category",
            [
                "Electronics",
                "Documents",
                "Books",
                "Bags",
                "Accessories",
                "Other"
            ]
        )

        location = st.text_input(
            "Where did you find the item?"
        )

        item_date = st.date_input(
            "Date Found",
            value=date.today()
        )

        description = st.text_area(
            "Description of the Found Item"
        )

        contact = st.text_input(
            "Your Contact Information"
        )

        submit = st.form_submit_button(
            "Submit Found Item Report"
        )

        if submit:

            if item_name and location and contact:

                report = {
                    "name": item_name,
                    "category": category,
                    "location": location,
                    "date": str(item_date),
                    "description": description,
                    "contact": contact,
                    "status": "Available"
                }

                st.session_state["items"]["found"].append(report)

                save_data()

                st.success(
                    "Your found item has been reported successfully!"
                )

            else:
                st.warning(
                    "Please fill in Item Name, Location and Contact."
                )


# -------------------------------
# BROWSE ITEMS
# -------------------------------

elif page == "Browse Items":

    st.header("📋 Browse Lost and Found Items")

    item_type = st.radio(
        "Choose item type:",
        ["Lost Items", "Found Items"],
        horizontal=True
    )

    if item_type == "Lost Items":
        records = st.session_state["items"]["lost"]
    else:
        records = st.session_state["items"]["found"]

    search = st.text_input(
        "🔎 Search by item name"
    )

    category_filter = st.selectbox(
        "Filter by Category",
        [
            "All",
            "Electronics",
            "Documents",
            "Books",
            "Bags",
            "Accessories",
            "Other"
        ]
    )

    filtered_records = []

    for item in records:

        name_match = search.lower() in item["name"].lower()

        category_match = (
            category_filter == "All"
            or item["category"] == category_filter
        )

        if name_match and category_match:
            filtered_records.append(item)

    if not filtered_records:

        st.info("No matching items found.")

    else:

        for index, item in enumerate(filtered_records):

            with st.expander(
                f"{item['name']} - {item['category']}"
            ):

                st.write("**Location:**", item["location"])
                st.write("**Date:**", item["date"])
                st.write("**Description:**", item["description"])
                st.write("**Contact:**", item["contact"])
                st.write("**Status:**", item["status"])

                if item_type == "Found Items":

                    if item["status"] == "Available":

                        if st.button(
                            "Mark as Claimed",
                            key=f"claim_{index}"
                        ):

                            original_index = records.index(item)
                            records[original_index]["status"] = "Claimed"

                            save_data()
                            st.rerun()


# -------------------------------
# ABOUT PAGE
# -------------------------------

elif page == "About":

    st.header("ℹ️ About Campus Connect")

    st.write("""
    Campus Connect is a Python-based Lost and Found
    Management System designed for college campuses.

    It provides a common platform where students can:

    1. Report lost belongings.
    2. Report items found on campus.
    3. Browse reported lost and found items.
    4. Search for belongings using item names.
    5. View contact information to help recover belongings.

    The application uses Python and Streamlit for its
    interface and JSON for local data storage.
    """)

    st.divider()

    st.subheader("Technologies Used")

    st.write("- Python")
    st.write("- Streamlit")
    st.write("- JSON")
    st.write("- VS Code")

    st.success(
        "Helping students reconnect with their belongings!"
    )

