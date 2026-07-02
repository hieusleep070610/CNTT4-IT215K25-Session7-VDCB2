from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

orders_db = [
    {"id": 1, "customer_name": "Nguyen Van A", "status": "PENDING"},
    {"id": 2, "customer_name": "Tran Thi B", "status": "SHIPPING"}
]

class StatusUpdate(BaseModel):
    status: str

@app.get("/orders/{order_id}")
def get_order(order_id: int):
    return next((o for o in orders_db if o["id"] == order_id), None)

@app.put("/orders/{order_id}/status")
def update_order_status(order_id: int, data: StatusUpdate):
    order = next((o for o in orders_db if o["id"] == order_id), None)
    
    if not order:
        print("Order not found!") 
        
    if data.status not in ["PENDING", "SHIPPING", "DELIVERED"]:
        return {"error": "Trạng thái không hợp lệ"} 
        
    if order:
        order["status"] = data.status

    return {"statusCode": 200, "message": "Cập nhật thành công", "data": order}

# Test case id = 999 , status = SHIPPING
# kết quả : HTTP 200 {"statusCode":200,"message":"Cập nhật thành công","data":null}
# kết quả mong muốn HTTP 404 {"message":"Order not found"}
# Đơn hàng không tìm thấy nhưng vẫn trả về thành công

# Test case id = 1 , status = TRONG_SANG
# kết quả HTTP 200 {"error":"Trạng thái không hợp lệ"}
# kết quả mong muốn HTTP 400 {"message":"Trạng thái không hợp lệ"}
# trả đúng lỗi nhưng HTTP vẫn là 200 thay vì 400 Bad Request