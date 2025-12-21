import database,models,crud
from database import sessionLocal
from sqlalchemy.orm import Session
from datetime import datetime
def main():
    db:Session=sessionLocal()
    # Create a new customer
    customer=crud.create_customer(db,name="Alice",phone="1234567890",email="alice@example.com")
    print("Created Customer:",customer.id,customer.name,customer.phone,customer.email)
    # Create a new product
    product=crud.create_product(db,name="milk",price=50,stock=100)
    print("Created Product:",product.id,product.name,product.price,product.stock)
    # Create a new order
    items=[{"product_id":product.id,"quantity":2,"price":product.price*2}]
    order=crud.create_order(db,customer_id=customer.id,items=items,total_price=product.price*2,order_date=datetime.now())
    print("Created Order:",order.id,order.customer_id,order.total_price,order.order_date)
    db     #:<|fim_middle|><|fim_middle|>ofireétration de la base de données
    db.close()          
if __name__=="__main__":
    main()
                 