from sqlalchemy import Column,Integer,String,DateTime,ForeignKey
from sqlalchemy.orm import relationship
from database import Base


""" customer-table 
name:str,phone:int,email:str
"""
class Customer(Base):
    __tablename__='customer'
    id=Column(Integer,primary_key=True,index=True)
    name=Column(String)
    phone=Column(String)
    email=Column(String)
    orders=relationship("Order",back_populates="customer")

""" product-table
  id:pk ,product name:str,price:int,stock:int"""
class Product(Base):
    __tablename__='product'
    id=Column(Integer,primary_key=True)
    name=Column(String)
    price=Column(Integer)
    stock=Column(Integer)
    order_items=relationship("OrderItem",back_populates="product")

""" orders 
 id=pk,customer_id:fk,coustmer.id,price:int,order_date:datetime
  when customer places an order for a product"""  
class Order(Base):
        __tablename__='order'
        id=Column(Integer,primary_key=True)
        customer_id=Column(Integer,ForeignKey('customer.id'))
      
        total_price=Column(Integer)
        order_date=Column(DateTime)
        order_items=relationship("OrderItem",back_populates="order")
    
        customer=relationship("Customer",back_populates="orders")
            
"""oredritems
id=pk,order_id:oreder.id,fk,product_id: product.id,fk,quantity:int,price:int
 when a product is ordered in an order"""        
class OrderItem(Base):
     __tablename__='order_item'
     id=Column(Integer,primary_key=True)
     order_id=Column(Integer,ForeignKey('order.id'))
     product_id=Column(Integer,ForeignKey('product.id'))
     quantity=Column(Integer)
     price=Column(Integer)
     order=relationship("Order",back_populates="order_items")
     product=relationship("Product",back_populates="order_items")
