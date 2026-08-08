from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.database import get_connection

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


class ProductCreate(BaseModel):
    product_code: str
    product_name: str
    category: str | None = None
    brand: str | None = None
    unit: str | None = None
    purchase_price: float = 0
    selling_price: float = 0
    gst: float = 0
    opening_stock: float = 0
    current_stock: float = 0
    reorder_level: float = 0
    active: int = 1


class ProductUpdate(BaseModel):
    product_name: str | None = None
    category: str | None = None
    brand: str | None = None
    unit: str | None = None
    purchase_price: float | None = None
    selling_price: float | None = None
    gst: float | None = None
    reorder_level: float | None = None
    active: int | None = None


@router.get("/")
def get_products():
    conn = get_connection()

    products = conn.execute(
        "SELECT * FROM products ORDER BY product_name"
    ).fetchall()

    conn.close()

    return {
        "success": True,
        "products": [dict(product) for product in products]
    }


@router.post("/")
def create_product(product: ProductCreate):
    conn = get_connection()

    existing = conn.execute(
        "SELECT id FROM products WHERE product_code = ?",
        (product.product_code,)
    ).fetchone()

    if existing:
        conn.close()
        raise HTTPException(
            status_code=400,
            detail="Product code already exists"
        )

    cursor = conn.execute(
        """
        INSERT INTO products (
            product_code,
            product_name,
            category,
            brand,
            unit,
            purchase_price,
            selling_price,
            gst,
            opening_stock,
            current_stock,
            reorder_level,
            active
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            product.product_code,
            product.product_name,
            product.category,
            product.brand,
            product.unit,
            product.purchase_price,
            product.selling_price,
            product.gst,
            product.opening_stock,
            product.current_stock,
            product.reorder_level,
            product.active
        )
    )

    conn.commit()

    product_id = cursor.lastrowid

    conn.close()

    return {
        "success": True,
        "message": "Product created successfully",
        "product_id": product_id
    }


@router.get("/{product_id}")
def get_product(product_id: int):
    conn = get_connection()

    product = conn.execute(
        "SELECT * FROM products WHERE id = ?",
        (product_id,)
    ).fetchone()

    conn.close()

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return {
        "success": True,
        "product": dict(product)
    }


@router.put("/{product_id}")
def update_product(product_id: int, product: ProductUpdate):
    conn = get_connection()

    existing = conn.execute(
        "SELECT * FROM products WHERE id = ?",
        (product_id,)
    ).fetchone()

    if existing is None:
        conn.close()
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    data = product.model_dump(exclude_unset=True)

    if not data:
        conn.close()
        raise HTTPException(
            status_code=400,
            detail="No fields provided for update"
        )

    updates = []
    values = []

    for field, value in data.items():
        updates.append(f"{field} = ?")
        values.append(value)

    values.append(product_id)

    conn.execute(
        f"""
        UPDATE products
        SET {", ".join(updates)}
        WHERE id = ?
        """,
        values
    )

    conn.commit()
    conn.close()

    return {
        "success": True,
        "message": "Product updated successfully"
    }


@router.delete("/{product_id}")
def deactivate_product(product_id: int):
    conn = get_connection()

    existing = conn.execute(
        "SELECT id FROM products WHERE id = ?",
        (product_id,)
    ).fetchone()

    if existing is None:
        conn.close()
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    conn.execute(
        "UPDATE products SET active = 0 WHERE id = ?",
        (product_id,)
    )

    conn.commit()
    conn.close()

    return {
        "success": True,
        "message": "Product deactivated successfully"
    }