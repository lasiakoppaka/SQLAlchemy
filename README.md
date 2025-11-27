# Shop Database Management System 🛍️

A SQLAlchemy-based relational database project demonstrating CRUD operations with Users, Products, and Orders.

## 📋 Project Overview

This project implements a simple shop management system using Python and SQLAlchemy. It demonstrates:
- Database schema design with three related tables
- One-to-Many relationships (User → Orders, Product → Orders)
- CRUD operations (Create, Read, Update, Delete)
- Advanced queries and data manipulation

## 🗄️ Database Schema

### Tables

**Users**
- `id` (Primary Key)
- `name` (String)
- `email` (String, Unique)

**Products**
- `id` (Primary Key)
- `name` (String)
- `price` (Integer)

**Orders**
- `id` (Primary Key)
- `user_id` (Foreign Key → Users)
- `product_id` (Foreign Key → Products)
- `quantity` (Integer)
- `status` (Boolean - shipped status)

### Relationships
- One User can have many Orders
- One Product can appear in many Orders
- Each Order belongs to one User and one Product

## 💻 Usage

The script will automatically:
1. Create the database tables
2. Insert sample data (2 users, 3 products, 4 orders)
3. Perform various queries to demonstrate functionality
4. Update a product price
5. Display unshipped orders
6. Count orders per user

## 🔧 Features Implemented

### Part 1-3: Setup & Table Creation ✅
- SQLAlchemy engine and session configuration
- Three table models with proper relationships
- Database creation using SQLite

### Part 4: Data Insertion ✅
- 2 Users added
- 3 Products added
- 4 Orders with varying quantities

### Part 5: Query Operations ✅
- Retrieve all users
- Retrieve all products
- Retrieve all orders with joined data
- Update product price
- Delete user by ID (with cascade delete for orders)

### Part 6: Bonus Features ✅
- `status` column for shipped/unshipped orders
- Query unshipped orders
- Count orders per user

## 📁 Project Structure
```
shop-database-project/
├── shop_database.py    # Main Python script
├── shop.db            # SQLite database (generated after running)
└── README.md          # This file
```

## 🎯 Key Concepts Demonstrated

- **ORM (Object-Relational Mapping)**: Using SQLAlchemy to map Python classes to database tables
- **Foreign Keys**: Establishing relationships between tables
- **Cascade Operations**: Automatic deletion of related orders when a user is deleted
- **Session Management**: Using SQLAlchemy sessions for database transactions
- **CRUD Operations**: Full implementation of Create, Read, Update, Delete
