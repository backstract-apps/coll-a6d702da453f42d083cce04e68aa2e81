from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/users/')
async def get_users(db: Session = Depends(get_db)):
    try:
        return await service.get_users(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/id')
async def get_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/users/')
async def post_users(raw_data: schemas.PostUsers, db: Session = Depends(get_db)):
    try:
        return await service.post_users(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/users/id/')
async def put_users_id(raw_data: schemas.PutUsersId, db: Session = Depends(get_db)):
    try:
        return await service.put_users_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/users/id')
async def delete_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/pictures/')
async def get_pictures(db: Session = Depends(get_db)):
    try:
        return await service.get_pictures(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/pictures/id')
async def get_pictures_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_pictures_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/pictures/')
async def post_pictures(raw_data: schemas.PostPictures, db: Session = Depends(get_db)):
    try:
        return await service.post_pictures(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/pictures/id/')
async def put_pictures_id(raw_data: schemas.PutPicturesId, db: Session = Depends(get_db)):
    try:
        return await service.put_pictures_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/pictures/id')
async def delete_pictures_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_pictures_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/interactions/')
async def get_interactions(db: Session = Depends(get_db)):
    try:
        return await service.get_interactions(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/interactions/id')
async def get_interactions_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_interactions_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/interactions/')
async def post_interactions(raw_data: schemas.PostInteractions, db: Session = Depends(get_db)):
    try:
        return await service.post_interactions(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/interactions/id/')
async def put_interactions_id(raw_data: schemas.PutInteractionsId, db: Session = Depends(get_db)):
    try:
        return await service.put_interactions_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/interactions/id')
async def delete_interactions_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_interactions_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/billing_and_pricings/')
async def get_billing_and_pricings(db: Session = Depends(get_db)):
    try:
        return await service.get_billing_and_pricings(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/billing_and_pricings/id')
async def get_billing_and_pricings_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_billing_and_pricings_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/billing_and_pricings/')
async def post_billing_and_pricings(raw_data: schemas.PostBillingAndPricings, db: Session = Depends(get_db)):
    try:
        return await service.post_billing_and_pricings(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/billing_and_pricings/id/')
async def put_billing_and_pricings_id(raw_data: schemas.PutBillingAndPricingsId, db: Session = Depends(get_db)):
    try:
        return await service.put_billing_and_pricings_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/billing_and_pricings/id')
async def delete_billing_and_pricings_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_billing_and_pricings_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

