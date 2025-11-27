"""
SQLAlchemy Database Project - Shop Management System
This script demonstrates creating and managing a relational database with Users, Products, and Orders.
"""

from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship

# Part 1: Setup
engine = create_engine('sqlite:///shop.db')
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()


# Part 2: Define Tables
class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    
    # Relationship: A user can have many orders
    orders = relationship('Order', back_populates='user', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f"<User(id={self.id}, name='{self.name}', email='{self.email}')>"


class Product(Base):
    __tablename__ = 'products'
    
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    price = Column(Integer, nullable=False)
    
    # Relationship: A product can appear in many orders
    orders = relationship('Order', back_populates='product')
    
    def __repr__(self):
        return f"<Product(id={self.id}, name='{self.name}', price=${self.price})>"


class Order(Base):
    __tablename__ = 'orders'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    product_id = Column(Integer, ForeignKey('products.id'), nullable=False)
    quantity = Column(Integer, nullable=False)
    status = Column(Boolean, default=False)  # Bonus: False = not shipped, True = shipped
    
    # Relationships
    user = relationship('User', back_populates='orders')
    product = relationship('Product', back_populates='orders')
    
    def __repr__(self):
        return f"<Order(id={self.id}, user_id={self.user_id}, product_id={self.product_id}, quantity={self.quantity}, shipped={self.status})>"


# Part 3: Create Tables
def create_tables():
    """Create all tables in the database"""
    Base.metadata.create_all(engine)
    print("✅ Tables created successfully!")


# Part 4: Insert Data
def insert_sample_data():
    """Add sample users, products, and orders to the database"""
    
    # Add 2 users
    user1 = User(name='Alice Johnson', email='alice@example.com')
    user2 = User(name='Bob Smith', email='bob@example.com')
    
    session.add_all([user1, user2])
    session.commit()
    print("✅ Users added!")
    
    # Add 3 products
    product1 = Product(name='Laptop', price=1200)
    product2 = Product(name='Mouse', price=25)
    product3 = Product(name='Keyboard', price=75)
    
    session.add_all([product1, product2, product3])
    session.commit()
    print("✅ Products added!")
    
    # Add 4 orders
    order1 = Order(user_id=user1.id, product_id=product1.id, quantity=1, status=True)
    order2 = Order(user_id=user1.id, product_id=product2.id, quantity=2, status=False)
    order3 = Order(user_id=user2.id, product_id=product2.id, quantity=3, status=True)
    order4 = Order(user_id=user2.id, product_id=product3.id, quantity=1, status=False)
    
    session.add_all([order1, order2, order3, order4])
    session.commit()
    print("✅ Orders added!")


# Part 5: Queries
def query_all_users():
    """Retrieve and print all users"""
    print("\n" + "="*50)
    print("ALL USERS:")
    print("="*50)
    users = session.query(User).all()
    for user in users:
        print(f"ID: {user.id} | Name: {user.name} | Email: {user.email}")


def query_all_products():
    """Retrieve and print all products"""
    print("\n" + "="*50)
    print("ALL PRODUCTS:")
    print("="*50)
    products = session.query(Product).all()
    for product in products:
        print(f"ID: {product.id} | Name: {product.name} | Price: ${product.price}")


def query_all_orders():
    """Retrieve and print all orders with user and product details"""
    print("\n" + "="*50)
    print("ALL ORDERS:")
    print("="*50)
    orders = session.query(Order).all()
    for order in orders:
        print(f"Order #{order.id} | User: {order.user.name} | Product: {order.product.name} | Quantity: {order.quantity} | Shipped: {order.status}")


def update_product_price(product_id, new_price):
    """Update a product's price"""
    product = session.query(Product).filter_by(id=product_id).first()
    if product:
        old_price = product.price
        product.price = new_price
        session.commit()
        print(f"\n✅ Updated {product.name} price from ${old_price} to ${new_price}")
    else:
        print(f"\n❌ Product with ID {product_id} not found")


def delete_user(user_id):
    """Delete a user by ID"""
    user = session.query(User).filter_by(id=user_id).first()
    if user:
        user_name = user.name
        session.delete(user)
        session.commit()
        print(f"\n✅ Deleted user: {user_name} (ID: {user_id})")
    else:
        print(f"\n❌ User with ID {user_id} not found")


# Part 6: Bonus Queries
def query_unshipped_orders():
    """Query all orders that are not shipped"""
    print("\n" + "="*50)
    print("UNSHIPPED ORDERS:")
    print("="*50)
    unshipped = session.query(Order).filter_by(status=False).all()
    for order in unshipped:
        print(f"Order #{order.id} | User: {order.user.name} | Product: {order.product.name} | Quantity: {order.quantity}")


def count_orders_per_user():
    """Count total number of orders per user"""
    print("\n" + "="*50)
    print("ORDERS PER USER:")
    print("="*50)
    users = session.query(User).all()
    for user in users:
        order_count = len(user.orders)
        print(f"{user.name}: {order_count} order(s)")


# Main execution
def main():
    """Main function to run all operations"""
    print("🚀 Starting Shop Database Project...")
    print()
    
    # Create tables
    create_tables()
    
    # Insert sample data
    insert_sample_data()
    
    # Run queries
    query_all_users()
    query_all_products()
    query_all_orders()
    
    # Update a product price
    update_product_price(product_id=2, new_price=30)
    
    # Show updated products
    query_all_products()
    
    # Bonus queries
    query_unshipped_orders()
    count_orders_per_user()
    
    # Delete a user (uncomment to test - will also delete their orders due to cascade)
    # delete_user(user_id=1)
    # query_all_users()
    
    print("\n✅ All operations completed successfully!")
    print("\n💾 Database saved as 'shop.db'")


if __name__ == "__main__":
    main()