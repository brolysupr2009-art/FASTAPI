from fastapi import APIRouter,HTTPException,Depends
from mysite.database.models import ProductImage
from mysite.database.schema import ProductImageInputSchema,ProductImageOutSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List


product_images_router = APIRouter(prefix="/product_image", tags=["product_image CRUD"])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@product_images_router.post('{productimage_id}', response_model=ProductImageOutSchema)
async def create_product_images(product_images: ProductImageInputSchema, db: Session = Depends(get_db)):
    product_images_db = ProductImage(**product_images.dict())
    db.add(product_images_db)
    db.commit()
    db.refresh(product_images_db)
    return product_images_db


@product_images_router.get('{productimage_id}', response_model=List[ProductImageOutSchema])
async def get_product_images(db: Session = Depends(get_db)):
    return db.query(ProductImage).all()


@product_images_router.get('/{productimage_id}/', response_model=ProductImageOutSchema)
async def detail_product_images(product_images_id: int, db: Session = Depends(get_db)):
    product_images_db = db.query(ProductImage).filter(ProductImage.id == product_images_id).first()
    if not product_images_db:
        raise HTTPException(status_code=400, detail="User not found")

    return product_images_db

@product_images_router.put('/{productimage_id}/', response_model=dict)
async def update_product_images(product_images_id: int, product_images: ProductImageOutSchema,
                          db: Session = Depends(get_db)):
    product_images_db = db.query(ProductImage).filter(ProductImage.id == product_images_id).first()
    if not product_images_db:
        raise HTTPException(status_code=400, detail="image not found")
    for product_images_key, product_images_value in product_images.dict().items():
        setattr(product_images_db, product_images_key, product_images_value)

    db.commit()
    db.refresh(product_images_db)
    return {'message': 'продукт изменен'}


@product_images_router.delete('/{product_id}/', response_model=dict)
async def delete_product_images(product_id: int, db: Session = Depends(get_db)):
    product_db = db.query(ProductImage).filter(ProductImage.id == product_id).first()
    if not product_db:
        raise HTTPException(status_code=400, detail="image not found")
    db.delete(product_id)
    db.commit()
    db.refresh(product_db)
    return {'message': 'картинка удалена'}



