from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(title="API Quản lý sản phẩm cơ bản")

# 2. Dữ liệu ban đầu
products = [
    {"id": 1, "name": "Keyboard", "price": 500000.0},
    {"id": 2, "name": "Mouse", "price": 300000.0}
]

# Định nghĩa Pydantic Model để validate dữ liệu đầu vào
class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1, description="Tên sản phẩm không được rỗng")
    price: float = Field(..., gt=0, description="Giá sản phẩm phải lớn hơn 0")


### API 1: Thêm sản phẩm (POST /products)
@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product_in: ProductCreate):
    # Tự động tăng ID dựa trên ID lớn nhất hiện tại
    new_id = max([p["id"] for p in products]) + 1 if products else 1
    
    new_product = {
        "id": new_id,
        "name": product_in.name,
        "price": product_in.price
    }
    products.append(new_product)
    return new_product

### API 2: Lấy danh sách sản phẩm (GET /products)
@app.get("/products")
def get_products():
    return products

### API 3: Xóa sản phẩm (DELETE /products/{product_id})
@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for index, product in enumerate(products):
        if product["id"] == product_id:
            deleted_product = products.pop(index)
            return {"message": "Xóa thành công", "product": deleted_product}
            
    # Nếu không tìm thấy, trả về lỗi 404 đúng định dạng yêu cầu
    raise HTTPException(status_code=404, detail="Product not found")