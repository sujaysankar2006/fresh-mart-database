from sqlalchemy.orm import Session
from models import Customer,Product,Order,OrderItem
from database import sessionLocal,engine,Base

Base.metadata.create_all(bind=engine)

def create_customer(db:Session,name:str,phone:str,email:str):
    new_customer=Customer(name=name,phone=phone,email=email)
    db.add(new_customer)
    db.commit()
    db.refresh(new_customer)
    return new_customer
def get_all_customer(db:Session):
    return db.query(Customer).all()

def update_customer_phone(db:Session,name:str,phone:str):
    updatednumber=db.query(Customer).filter(Customer.name==name).first()
    if updatednumber:
        updatednumber.phone=phone
        db.commit()
        db.refresh(updatednumber)
        return updatednumber
    return None
def delete_customer(db:Session,name:str):
    deleted= db.query(Customer).filter(Customer.name==name).delete()
    if deleted:
        db.commit()
    return deleted

def create_product(db:Session,name:str,price:int,stock:int):
    new_product=Product(name=name,price=price,stock=stock)
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product
def get_all_products(db:Session):
    return db.query(Product).all()  
def update_stocks(db:Session,name:str,stock:int):
    updatestock=db.query(Product).filter(Product.name==name).first()
    if updatestock:
        updatestock.stock=stock
        db.commit()
        db.refresh(updatestock)
        return updatestock
    return None
def delete_product(db:Session,name:str):
    deleted_product= db.query(Product).filter(Product.name==name).delete()
    if deleted_product:
        db.commit()
    return deleted_product

def create_order(db, customer_id, items, total_price, order_date):
    order = Order(customer_id=customer_id, total_price=total_price, order_date=order_date)
    db.add(order)
    db.commit()
    db.refresh(order)

    # Insert order items
    for item in items:
        order_item = OrderItem(
            order_id=order.id,
            product_id=item['product_id'],
            quantity=item['quantity'],
            price=item['quantity'] * item["price"]
        )
        db.add(order_item)

        # reduce stock
        product = db.query(Product).filter(Product.id == item['product_id']).first()
        product.stock -= item['quantity']

    db.commit()
    return order
def get_all_orders(db:Session):
    return db.query(Order).all()  
def delete_order(db:Session,order_id:int):
     db.query(OrderItem).filter(OrderItem.order_id==order_id).delete()
     deleted=db.query(Order).filter(Order.id==order_id).delete()
     if deleted:
        db.commit()
     return deleted