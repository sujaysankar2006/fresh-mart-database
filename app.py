import streamlit as st
import crud,models,database
from database import sessionLocal
from sqlalchemy.orm import Session  
db:Session=sessionLocal()
st.sidebar.title("Fresh Mart Menu")

menu = st.sidebar.radio(
    "Select Section",
    ["Customer Management", "Product Management", "Order Management","update customer details","update product stock"]
)
if menu == "Customer Management":
    st.subheader("Customer Management")
    st.write("### Create Customer")
    name=st.text_input("Name")
    phone=st.text_input("Phone")
    email=st.text_input("Email")
    if st.button("Create Customer"):
       customer=crud.create_customer(db,name,phone,email)
       st.success(f"Customer Created: {customer.id} - {customer.name}")    
    elif st.button("View All Customers"):
        customers=crud.get_all_customer(db)
        for cust in customers:
            
            st.write(f"{cust.id} - {cust.name} - {cust.phone} - {cust.email}")
elif menu == "Product Management":
    st.subheader("Product Management")
    st.write("### Create Product")
    prod_name=st.text_input("Product Name")     
    prod_price=st.number_input("Price",min_value=0)
    prod_stock=st.number_input("Stock",min_value=0)
    if st.button("Create Product"):
        product=crud.create_product(db,prod_name,prod_price,prod_stock)
        st.success(f"Product Created: {product.id} - {product.name}")
    
    elif st.button("View All Products"):
        products=crud.get_all_products(db)
        for prod in products:
            st.write(f"{prod.id} - {prod.name} - {prod.price} - {prod.stock}")
elif menu == "Order Management":
    st.subheader("Order Management")
    st.write("### Create Order")
    order_customer_id=st.number_input("Customer ID",min_value=1)
    order_product_id=st.number_input("Product ID",min_value=1)
    order_quantity=st.number_input("Quantity",min_value=1)
    if st.button("Create Order"):
        
        product=crud.get_all_products(db)
        selected_product=None
        for prod in product:
            if prod.id==order_product_id:
                selected_product=prod
                break
        if selected_product and selected_product.stock>=order_quantity:
            total_price=selected_product.price*order_quantity
            items=[{"product_id":selected_product.id,"quantity":order_quantity,"price":selected_product.price}]
            order=crud.create_order(db,customer_id=order_customer_id,items=items,total_price=total_price,order_date=None)
            # Update product stock
            new_stock=selected_product.stock - order_quantity
            crud.update_stocks(db,selected_product.name,new_stock)
            st.success(f"Order Created: {order.id} for Customer ID {order.customer_id} with Total Price {order.total_price}")
        else:
            st.error("Insufficient Stock or Product Not Found")
elif menu=="update customer details":
    st.write("### Update Customer details")
    upd_name=st.text_input("Customer Name to Update Phone")
    upd_phone=st.text_input("New Phone Number")
    if st.button("Update phnone number"):               
        updated_customer=crud.update_customer_phone(db,upd_name,upd_phone)
        if updated_customer:
            st.success(f"Updated Phone for {updated_customer.name} to {updated_customer.phone}")
        else:
            st.error("Customer Not Found")
    elif st.button("Delete Customer"):
        del_name=st.text_input("Customer name to delete")
        deleted=crud.delete_customer(db,del_name)
        if deleted:
            st.success(f"Deleted Customer: {del_name}")
        else:
            st.error("Customer Not Found")
elif menu=="update product stock":
    st.write('### Update Product Stock')
    upd_prod_name=st.text_input("Product Name to Update Stock")
    upd_stock=st.number_input("New Stock",min_value=0)          
    if st.button("Update Stock"):               
        updated_product=crud.update_stocks(db,upd_prod_name,upd_stock)
        if updated_product:
            st.success(f"Updated Stock for {updated_product.name} to {updated_product.stock}")
        else:
            st.error("Product Not Found")
    elif st.button("Delete Product"):
        del_prod_name=st.text_input("Product Name to Delete")
        deleted_product=crud.delete_product(db,del_prod_name)
        if deleted_product:
            st.success(f"Deleted Product: {del_prod_name}")
        else:
            st.error("Product Not Found")  
else:
    st.write("Select a menu option to manage Fresh Mart database.")
    st.subheader("Customer Management")
    st.write("### Create Customer")
    name=st.text_input("Name")
    phone=st.text_input("Phone")
    email=st.text_input("Email")
    if st.button("Create Customer"):
       customer=crud.create_customer(db,name,phone,email)
       st.success(f"Customer Created: {customer.id} - {customer.name}")    
    elif st.button("View All Customers"):
        customers=crud.get_all_customer(db)
        for cust in customers:
            
            st.write(f"{cust.id} - {cust.name} - {cust.phone} - {cust.email}")
        
               
# st.write("### Update Customer Phone")
# upd_name=st.text_input("Customer Name to Update Phone")
# upd_phone=st.text_input("New Phone Number")
# if st.button("Update Harundry"):               
#     updated_customer=crud.update_customer_phone(db,upd_name,upd_phone)
#     if updated_customer:
#         st.success(f"Updated Phone for {updated_customer.name} to {updated_customer.phone}")
#     else:
#         st.error("Customer Not Found")
# st.write("### Delete Customer")
# del_name=st.text_input("Customer Name to Delete")
# if st.button("Delete Customer"):
#     deleted=crud.delete_customer(db,del_name)
#     if deleted:
#         st.success(f"Deleted Customer: {del_name}")
#     else:
#         st.error("Customer Not Found")
# st.subheader("Product Management")
# st.write("### Create Product")
# st.sidebar.title("Fresh Mart Menu")

# prod_name=st.text_input("Product Name")     
# prod_price=st.number_input("Price",min_value=0)
# prod_stock=st.number_input("Stock",min_value=0)
# if st.button("Create Product"):
#     product=crud.create_product(db,prod_name,prod_price,prod_stock)
#     st.success(f"Product Created: {product.id} - {product.name}")

# elif st.button("View All Products"):
#     products=crud.get_all_products(db)
#     for prod in products:
#         st.write(f"{prod.id} - {prod.name} - {prod.price} - {prod.stock}")
# st.write("### Update Product Stock")
# upd_prod_name=st.text_input("Product Name to Update Stock")
# upd_stock=st.number_input("New Stock",min_value=0)          
# if st.button("Update Stock"):               
#     updated_product=crud.update_stocks(db,upd_prod_name,upd_stock)
#     if updated_product:
#         st.success(f"Updated Stock for {updated_product.name} to {updated_product.stock}")
#     else:
#         st.error("Product Not Found")
# st.write("### Delete Product")
# del_prod_name=st.text_input("Product Name to Delete")
# if st.button("Delete Product"):
#     deleted_product=crud.delete_product(db,del_prod_name)
#     if deleted_product:
#         st.success(f"Deleted Product: {del_prod_name}")
#     else:
#         st.error("Product Not Found")   
# st.subheader("Order Management")
# st.write("### Create Order")
# order_customer_id=st.number_input("Customer ID",min_value=1)
# order_product_id=st.number_input("Product ID",min_value=1)
# order_quantity=st.number_input("Quantity",min_value=1)
# if st.button("Create Order"):

#     product=crud.get_all_products(db)
#     selected_product=None
#     for prod in product:
#         if prod.id==order_product_id:
#             selected_product=prod
#             break
#     if selected_product and selected_product.stock>=order_quantity:
#         total_price=selected_product.price*order_quantity
#         items=[{"product_id":selected_product.id,"quantity":order_quantity,"price":selected_product.price}]
#         order=crud.create_order(db,customer_id=order_customer_id,items=items,total_price=total_price,order_date=None)
#         # Update product stock
#         new_stock=selected_product.stock - order_quantity
#         crud.update_stocks(db,selected_product.name,new_stock)
#         st.success(f"Order Created: {order.id} for Customer ID {order.customer_id} with Total Price {order.total_price}")
#     else:
#         st.error("Insufficient Stock or Product Not Found")
#         db.close()
#         db.add(order_item)
#         db.commit()