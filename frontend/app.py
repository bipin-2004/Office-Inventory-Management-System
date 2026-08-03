import pandas as pd
import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Office Inventory Management", layout="wide")

st.title("Inventory Management System")
st.caption("Built with FastAPI, Streamlit and MySQL")

menu = st.sidebar.selectbox(
    "Choose Option",
    [
        "View Products",
        "Add Product",
        "Update Product",
        "Delete Product"
    ]
)
if menu == "View Products":

    response = requests.get(f"{API_URL}/products")

    if response.status_code == 200:

        products = response.json()

        
        total_products = len(products)

        total_value = sum(
            product["price"] * product["quantity"]
            for product in products
        )

        low_stock = sum(
            1 for product in products
            if product["quantity"] < 5
        )

        categories = len(
            set(product["category"] for product in products)
        )

        st.subheader("Inventory Dashboard")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Total Products", total_products)

        with col2:
            st.metric("Inventory Value", f"₹{total_value:,.2f}")

        with col3:
            st.metric("Low Stock", low_stock)

        with col4:
            st.metric("Categories", categories)

        st.divider()

        
        search = st.text_input("Search Product")

        
        category_list = sorted(
            list(set(product["category"] for product in products))
        )

        selected_category = st.selectbox(
            "Filter by Category",
            ["All"] + category_list
        )

        filtered_products = []

        for product in products:

            if search.lower() not in product["name"].lower():
                continue

            if (
                selected_category != "All"
                and product["category"] != selected_category
            ):
                continue

            filtered_products.append(product)

        st.subheader("Product List")

        df = pd.DataFrame(filtered_products)

        st.dataframe(df, use_container_width=True)

        csv = df.to_csv(index=False).encode("utf-8")
        

        st.download_button(
            label="Download Inventory CSV",
            data=csv,
            file_name="inventory.csv",
            mime="text/csv"
        )

    else:
        st.error("Unable to fetch products.")

if menu == "Add Product":
    st.subheader("Add New Product")

    with st.form("add_product_form"):
        name = st.text_input("Product Name")
        category = st.text_input("Category")
        price = st.number_input("Price", min_value=0.0, format="%.2f")
        quantity = st.number_input("Quantity", min_value=0)
        supplier = st.text_input("Supplier")

        submitted = st.form_submit_button("Add Product")

        if submitted:
            product_data = {
                "name": name,
                "category": category,
                "price": price,
                "quantity": quantity,
                "supplier": supplier
            }

            response = requests.post(f"{API_URL}/products", json=product_data)

            if response.status_code == 200:
                st.success("Product added successfully!")
            else:
                st.error("Failed to add product")

if menu == "Update Product":
    st.subheader("Update Product")

    product_id = st.number_input("Enter Product ID to Update", min_value=1)

    response = requests.get(f"{API_URL}/products/{product_id}")

    if response.status_code == 200:
        product = response.json()

        with st.form("update_product_form"):
            name = st.text_input("Product Name", value=product["name"])
            category = st.text_input("Category", value=product["category"])
            price = st.number_input("Price", min_value=0.0, format="%.2f", value=product["price"])
            quantity = st.number_input("Quantity", min_value=0, value=product["quantity"])
            supplier = st.text_input("Supplier", value=product["supplier"])

            submitted = st.form_submit_button("Update Product")

            if submitted:
                updated_product_data = {
                    "name": name,
                    "category": category,
                    "price": price,
                    "quantity": quantity,
                    "supplier": supplier
                }

                update_response = requests.put(f"{API_URL}/products/{product_id}", json=updated_product_data)

                if update_response.status_code == 200:
                    st.success("Product updated successfully!")
                else:
                    st.error("Failed to update product")
    else:
        st.error("Product not found")

if menu == "Delete Product":
    st.subheader("Delete Product")

    product_id = st.number_input("Enter Product ID to Delete", min_value=1)

    if st.button("Delete Product"):
        response = requests.delete(f"{API_URL}/products/{product_id}")

        if response.status_code == 200:
            st.success("Product deleted successfully!")
        else:
            st.error("Failed to delete product")