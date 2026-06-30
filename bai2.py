# endpoint hiện tại đã có path parameter
# path parameter trong bài này là /orders/status
# biến status nhận giá trị truyền vòa khi gọi 
# dòng return

from fastapi import FastAPI
app = FastAPI()
orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]
@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    return_order = []
    found = 0
    for order in orders:
        if order['status'] == status:
            found += 1
            return_order.append(order)
    if found >= 1:
        return return_order
    else:
        return {
            'message' : 'Trạng thái đơn hàng không hợp lệ'
        }