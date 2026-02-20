from fastapi import APIRouter,HTTPException,Depends
from mysite.database.models import UserProfile
from mysite.database.schema import UserProfileInputSchema, UserProfileOutSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

user_router = APIRouter(prefix="/users", tags=["users CRUD"])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@user_router.post('{user_id}', response_model=UserProfileOutSchema)
async def create_user(user: UserProfileInputSchema, db: Session = Depends(get_db)):
    user_db = UserProfile(**user.dict())
    db.add(user_db)
    db.commit()
    db.refresh(user_db)
    return user_db

@user_router.get('{user_id}', response_model=List[UserProfileOutSchema])
async def get_user(db: Session = Depends(get_db)):
    return db.query(UserProfile).all()

@user_router.get('/{user_id}/', response_model=UserProfileOutSchema)
async def detail_user(user_id: int, db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if not user_db:
        raise HTTPException(status_code=400, detail="User not found")

    return user_db

@user_router.put('/{users_id}/', response_model=dict)
async def update_user(user_id: int, user: UserProfileInputSchema,
                          db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if not user_db:
        raise HTTPException(status_code=400, detail="product not found")
    for user_key, user_value in user.dict().items():
        setattr(user_db, user_key, user_value)

    db.commit()
    db.refresh(user_db)
    return {'message': 'продукт изменен'}


@user_router.delete('/{users_id}/', response_model=dict)
async def delete_user(users_id: int, db: Session = Depends(get_db)):
    users_db = db.query(UserProfile).filter(UserProfile.id == users_id).first()
    if not users_db:
        raise HTTPException(status_code=400, detail="users not found")
    db.delete(users_id)
    db.commit()
    db.refresh(users_db)
    return {'message': 'user удален'}
