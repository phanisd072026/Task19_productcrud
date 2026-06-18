from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

import models
import schemas
import crud

from database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Product Management API"
)


# --------------------------------------------------
# ADD PRODUCT
# --------------------------------------------------
@app.post(
    "/products",
    response_model=schemas.ProductResponse,
    status_code=status.HTTP_201_CREATED
)
def add_product(
    product: schemas.ProductCreate,
    db: Session = Depends(get_db)
):
    try:
        return crud.create_product(db, product)

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# --------------------------------------------------
# GET ALL PRODUCTS
# --------------------------------------------------
@app.get(
    "/products",
    response_model=list[schemas.ProductResponse]
)
def get_products(
    db: Session = Depends(get_db)
):
    try:
        return crud.get_all_products(db)

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# --------------------------------------------------
# GET PRODUCT BY ID
# --------------------------------------------------
@app.get(
    "/products/{id}",
    response_model=schemas.ProductResponse
)
def get_product(
    id: int,
    db: Session = Depends(get_db)
):
    product = crud.get_product_by_id(db, id)

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product


# --------------------------------------------------
# UPDATE PRODUCT
# --------------------------------------------------
@app.put(
    "/products/{id}",
    response_model=schemas.ProductResponse
)
def update_product(
    id: int,
    product: schemas.ProductUpdate,
    db: Session = Depends(get_db)
):
    updated_product = crud.update_product(
        db,
        id,
        product
    )

    if not updated_product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return updated_product


# --------------------------------------------------
# DELETE PRODUCT
# --------------------------------------------------
@app.delete("/products/{id}")
def delete_product(
    id: int,
    db: Session = Depends(get_db)
):
    deleted_product = crud.delete_product(db, id)

    if not deleted_product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return {
        "message": "Product deleted successfully"
    }