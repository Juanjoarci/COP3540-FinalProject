# COP3540 Final Project - *Shopping Cart Database System*

Student: **Juan Ciro**

## Overview

This project implements a relational database system for a shopping cart platform using MySQL. It includes database design, schema implementation, and a Python (Streamlit) interface to interact with the database.

## Features

* User registration and login system
* Role-based access (Customer / Seller)
* Customers can view merchandise and update profile information
* Sellers can manage and add merchandise
* Data stored and queried using MySQL

## Database Design

### ER Diagram
<img src='Diagrams/ER_Diagram.jpg' title='ER Diagram'/>

### Schema Diagram
<img src='Diagrams/Schema_Diagram.jpg' title='Schema Diagram'/>

## How to Run

1. Set up a MySQL database following the provided schemas
2. Update database credentials in `app.py`
3. Install dependencies: `pip install streamlit mysql-connector-python`
4. Run the app using streamlit run `app.py`

## App Preview

### Login
<img src='Images/Picture1.png' title='App Running 1'/>

### Customer Dashboard
<img src='Images/Picture2.png' title='App Running 2'/>

### Profile Management
<img src='Images/Picture3.png' title='App Running 3'/>

### Seller Dashboard
<img src='Images/Picture4.png' title='App Running 4'/>

### Registration
<img src='Images/Picture5.png' title='App Running 5'/>

## Notes

If used beyond a testing environment, database credentials should be stored in a `.env` file instead of being hardcoded.