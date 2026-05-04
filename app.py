import mysql.connector
import streamlit as st

# Connecting to MySQL database
cnx = mysql.connector.connect(
    user='root',
    password='database_password',
    host='localhost',
    database='BloomingdalesDB'
    )

# Creating a cursor
cursor = cnx.cursor()

# CSS code to align headers
st.markdown("""
<style>
    h1 {text-align: center;}
    h2 {text-align: center;}
    h3 {text-align: center;}
</style>
""", unsafe_allow_html=True)

st.title("Welcome to Bloomingdale's")

# Sidebar for login and registration
option = st.sidebar.radio("Select an option:", ["Login", "Register"])

# Login option
if option == "Login":
    st.sidebar.header("User Login")
    st.sidebar.markdown("Please enter your username and password")
    login_username = st.sidebar.text_input("Username:")
    login_password = st.sidebar.text_input("Password:", type="password")
    
    # if login is pressed after entering login information
    if st.sidebar.button("Login"):
        # Check user credentials in MySQL
        query = "SELECT * FROM Users WHERE username = %s AND password = %s"
        cursor.execute(query, (login_username, login_password))
        user = cursor.fetchone()
        
        # if login information is correct.
        if user:
            st.sidebar.success(f"Welcome, {user[1]}! You are logged in as a {user[4]}.")

            # Display different content based on the user's role in the main section
            st.write("-------------------------")
            if user[4] == "Customer":
                st.subheader("Shopping Dashboard")
                st.write("Merchandise for Sale")
                merchandise_query = """SELECT m.productID, m.name, m.quantity, s.company_name 
                                       FROM Merchandise m JOIN Seller s ON m.sellerID = s.sellerID"""
                cursor.execute(merchandise_query)
                merchandise_data = cursor.fetchall()

                if merchandise_data:
                    # Display merchandise information in a table
                    merchandise_table = {
                        'Product ID': [item[0] for item in merchandise_data],
                        'Product Name': [item[1] for item in merchandise_data],
                        'Quantity': [item[2] for item in merchandise_data],
                        'Seller Name': [item[3] for item in merchandise_data]
                    }
                    st.table(merchandise_table)
                else:
                    st.write("No merchandise available.")
                
                customer_id_query = "SELECT customerID FROM Customers WHERE userID = %s"
                cursor.execute(customer_id_query, (user[0],))
                customer_id = cursor.fetchone()
                
                # if customerID exist, pull up information.
                if customer_id:
                    user_info_query = "SELECT * FROM UserInfo WHERE customerID = %s"
                    cursor.execute(user_info_query, (customer_id[0],))
                    user_info = cursor.fetchone()

                    if user_info:
                        st.subheader("User Information")
                        st.write(f"Name: {user_info[2]}")
                        st.write(f"Address: {user_info[3]}")
                        st.write(f"Payment Method: {user_info[4]}")

                        # Update Profile Information
                        with st.form("Update Profile Information"):
                            new_name = st.text_input("New Name:")
                            new_address = st.text_input("New Address:")
                            new_payment_method = st.text_input("New Payment Method:")
                            submit_button = st.form_submit_button("Update Profile")

                            if submit_button:
                                update_query = "UPDATE UserInfo SET name = %s, address = %s, payment_method = %s WHERE customerID = %s"
                                cursor.execute(update_query, (new_name, new_address, new_payment_method, customer_id[0]))
                                cnx.commit()
                                st.success("Profile updated successfully!")

            elif user[4] == "Seller":
                st.subheader("Seller Dashboard")
                st.write("Merchandise for Sale")
                merchandise_query_seller = "SELECT * FROM Merchandise WHERE sellerID = (SELECT sellerID FROM Seller WHERE userID = %s)"
                cursor.execute(merchandise_query_seller, (user[0],))
                merchandise_data_seller = cursor.fetchall()

                if merchandise_data_seller:
                    # Display merchandise information for the seller in a table
                    merchandise_table_seller = {
                        'Product ID': [item[0] for item in merchandise_data_seller],
                        'Product Name': [item[2] for item in merchandise_data_seller],
                        'Quantity': [item[3] for item in merchandise_data_seller]
                    }
                    st.table(merchandise_table_seller)
                else:
                    st.write("You have no merchandise listed.")

                # Add new merchandise for the seller
                with st.form("Add Merchandise"):
                    new_product_name = st.text_input("Product Name:")
                    new_quantity = st.number_input("Quantity:", min_value=0)
                    submit_button = st.form_submit_button("Add Merchandise")

                    if submit_button:
                        seller_id_query = "SELECT sellerID FROM Seller WHERE userID = %s"
                        cursor.execute(seller_id_query, (user[0],))
                        seller_id = cursor.fetchone()

                        if seller_id:
                            add_merchandise_query = "INSERT INTO Merchandise (sellerID, name, quantity) VALUES (%s, %s, %s)"
                            cursor.execute(add_merchandise_query, (seller_id[0], new_product_name, new_quantity))
                            cnx.commit()
                            st.success("New merchandise added successfully!")

        #  if login information is incorrect
        else:
            st.sidebar.error("Invalid credentials. Please try again.")

# option to register a new username under the sidebar
elif option == "Register":
    st.sidebar.subheader("User Registration")
    st.sidebar.markdown("Please enter a valid username, password, email, and select your role")
    username = st.sidebar.text_input("Username:")
    password = st.sidebar.text_input("Password:", type="password")
    email = st.sidebar.text_input("Email:")
    role = st.sidebar.selectbox("Role:", ["Customer", "Seller"])

    if st.sidebar.button("Register"):
        # Inserting user data into MySQL
        query = "INSERT INTO Users (username, password, email, role_type) VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (username, password, email, role))
        cnx.commit()
        st.success("Registration successful!")

# Close the connection with MySQL
cursor.close()
cnx.close()
