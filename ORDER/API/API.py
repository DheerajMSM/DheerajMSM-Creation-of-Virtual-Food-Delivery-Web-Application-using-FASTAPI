# file: orders/api/api.py
from datetime import datetime
from ORDER.APP import APP, get_db_cursor
from starlette import status
from uuid import UUID # universally unique identifier
from starlette.responses import Response
from http import HTTPStatus
# from ORDERS.API.schemas import CreateOrderSchema, GetOrdersSchema, GetOrderSchema
import uuid
from fastapi import HTTPException, Request
from typing import Dict

# POST API for sending an order to a server 
# API consistes of an end point and name it according to convention
@APP.post('/ORDER')
# async = execution of a function does not depont on any function
# params and payload
# params url of string,
# payload contians body of url
async def create_order(request: Request):
    
    data = await request.json()
    # log statement in order to check the data
    print(data)
    
    id = str(uuid.uuid1())
    create_at = datetime.now()
    status = 'Created'
    
    connection, cursor = get_db_cursor()

    try:
        print('1')
        #execute a sql wuery
        cursor.execute("""
            insert  into orders( id, created, status) values
                (%s,%s,%s);
        """,(id, create_at,status))
        print('2')
        for items in data['ORDER']:
            product = items['product']
            size = items['size']
            quantity = items['quantity']
            
            cursor.execute("""
                        insert into order_items (product, orderid, size, quantity) values 
                            (%s, %s, %s, %s)
                    """, (product, id, size, quantity))     
                    
            
        
        connection.commit()
        return {
                "message": "Order has been successfully created!!",
                "id": id,
                "status": status,
                "create_dt":create_at
            }
        
        
    except Exception as e:
        
        print(f'There was an error inserting the data in to the db {e}')
        raise HTTPException(status_code = 500, detail = 'FAiled to insert data in the db')
        
        
        
# 

@APP.get('/ORDER')
async def get_orders():    
    connection, cursor = get_db_cursor()
    try:
        cursor.execute(
            """
            select * from orders
        """
        )
        orders = cursor.fetchall()

        if not orders:
            raise HTTPException(status_code=404, detail='No orders found')

        result = []
        for order in orders:
            cursor.execute("SELECT * FROM order_items WHERE orderid = %s", (order['id'],))
            order_items = cursor.fetchall()

            order_data = {
                'id': order['id'],
                'created': order['created'],
                'status': order['status'],
                'order': [
                    {
                        'product': item['product'],
                        'size': item['size'],
                        'quantity': item['quantity']
                    }
                    for item in order_items
                ]
            }
            result.append(order_data)

        return {"message": "Orders fetched successfully!!!", "orders": result}

    except Exception as e:
        print(f'There was an error in fetching the order {e}')
        raise HTTPException(status_code=500, detail='Failed to fetch orders from db')

# Fetching a information based on a particular order id
# Passing the information through the params
# Dynamically
@APP.get('/ORDER/{orderid}')
async def getordersonID(orderid : str):
    connection, cursor = get_db_cursor()
    try:
        print('1')
        cursor.execute("""
        select * from orders where id = %s               
        """,(orderid, ))
        order = cursor.fetchone()
        print(order)
        cursor.execute("""
        select * from order_items where orderid = %s               
        """,(orderid, ))
        order_items = cursor.fetchall()
        order_data = {
                'id': order['id'],
                'created': order['created'],
                'status': order['status'],
                'orderitems': [
                    {
                        'product': item['product'],
                        'size': item['size'],
                        'quantity': item['quantity']
                    }
                    for item in order_items
                ]
            }
        return {"message": "Orders fetched successfully!!!", "orders": order_data}
        
    
    except Exception as e:
        print(f'There was an error in fetching the order {e}')
        raise HTTPException(status_code=500, detail='Failed to fetch orders from db')

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()
