from sqlalchemy.orm import Session, aliased
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    name: str = raw_data.name
    login_details: str = raw_data.login_details
    personal_info: str = raw_data.personal_info

    record_to_be_added = {
        "name": name,
        "login_details": login_details,
        "personal_info": personal_info,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    name: str = raw_data.name
    login_details: str = raw_data.login_details
    personal_info: str = raw_data.personal_info

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "login_details": login_details,
            "personal_info": personal_info,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_pictures(db: Session):

    query = db.query(models.Pictures)

    pictures_all = query.all()
    pictures_all = (
        [new_data.to_dict() for new_data in pictures_all]
        if pictures_all
        else pictures_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pictures_all": pictures_all},
    }
    return res


async def get_pictures_id(db: Session, id: int):

    query = db.query(models.Pictures)
    query = query.filter(and_(models.Pictures.id == id))

    pictures_one = query.first()

    pictures_one = (
        (
            pictures_one.to_dict()
            if hasattr(pictures_one, "to_dict")
            else vars(pictures_one)
        )
        if pictures_one
        else pictures_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pictures_one": pictures_one},
    }
    return res


async def post_pictures(db: Session, raw_data: schemas.PostPictures):
    user_id: int = raw_data.user_id
    image_url: str = raw_data.image_url
    posted_at: str = raw_data.posted_at
    description: str = raw_data.description

    record_to_be_added = {
        "user_id": user_id,
        "image_url": image_url,
        "posted_at": posted_at,
        "description": description,
    }
    new_pictures = models.Pictures(**record_to_be_added)
    db.add(new_pictures)
    db.commit()
    db.refresh(new_pictures)
    pictures_inserted_record = new_pictures.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pictures_inserted_record": pictures_inserted_record},
    }
    return res


async def put_pictures_id(db: Session, raw_data: schemas.PutPicturesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    image_url: str = raw_data.image_url
    posted_at: str = raw_data.posted_at
    description: str = raw_data.description

    query = db.query(models.Pictures)
    query = query.filter(and_(models.Pictures.id == id))
    pictures_edited_record = query.first()

    if pictures_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "image_url": image_url,
            "posted_at": posted_at,
            "description": description,
        }.items():
            setattr(pictures_edited_record, key, value)

        db.commit()
        db.refresh(pictures_edited_record)

        pictures_edited_record = (
            pictures_edited_record.to_dict()
            if hasattr(pictures_edited_record, "to_dict")
            else vars(pictures_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pictures_edited_record": pictures_edited_record},
    }
    return res


async def delete_pictures_id(db: Session, id: int):

    query = db.query(models.Pictures)
    query = query.filter(and_(models.Pictures.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        pictures_deleted = record_to_delete.to_dict()
    else:
        pictures_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pictures_deleted": pictures_deleted},
    }
    return res


async def get_interactions(db: Session):

    query = db.query(models.Interactions)

    interactions_all = query.all()
    interactions_all = (
        [new_data.to_dict() for new_data in interactions_all]
        if interactions_all
        else interactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_all": interactions_all},
    }
    return res


async def get_interactions_id(db: Session, id: int):

    query = db.query(models.Interactions)
    query = query.filter(and_(models.Interactions.id == id))

    interactions_one = query.first()

    interactions_one = (
        (
            interactions_one.to_dict()
            if hasattr(interactions_one, "to_dict")
            else vars(interactions_one)
        )
        if interactions_one
        else interactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_one": interactions_one},
    }
    return res


async def post_interactions(db: Session, raw_data: schemas.PostInteractions):
    acting_user_id: int = raw_data.acting_user_id
    picture_id: int = raw_data.picture_id
    target_user_id: int = raw_data.target_user_id
    type: str = raw_data.type
    created_at: str = raw_data.created_at

    record_to_be_added = {
        "type": type,
        "created_at": created_at,
        "picture_id": picture_id,
        "acting_user_id": acting_user_id,
        "target_user_id": target_user_id,
    }
    new_interactions = models.Interactions(**record_to_be_added)
    db.add(new_interactions)
    db.commit()
    db.refresh(new_interactions)
    interactions_inserted_record = new_interactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_inserted_record": interactions_inserted_record},
    }
    return res


async def put_interactions_id(db: Session, raw_data: schemas.PutInteractionsId):
    id: int = raw_data.id
    acting_user_id: int = raw_data.acting_user_id
    picture_id: int = raw_data.picture_id
    target_user_id: int = raw_data.target_user_id
    type: str = raw_data.type
    created_at: str = raw_data.created_at

    query = db.query(models.Interactions)
    query = query.filter(and_(models.Interactions.id == id))
    interactions_edited_record = query.first()

    if interactions_edited_record:
        for key, value in {
            "id": id,
            "type": type,
            "created_at": created_at,
            "picture_id": picture_id,
            "acting_user_id": acting_user_id,
            "target_user_id": target_user_id,
        }.items():
            setattr(interactions_edited_record, key, value)

        db.commit()
        db.refresh(interactions_edited_record)

        interactions_edited_record = (
            interactions_edited_record.to_dict()
            if hasattr(interactions_edited_record, "to_dict")
            else vars(interactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_edited_record": interactions_edited_record},
    }
    return res


async def delete_interactions_id(db: Session, id: int):

    query = db.query(models.Interactions)
    query = query.filter(and_(models.Interactions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        interactions_deleted = record_to_delete.to_dict()
    else:
        interactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interactions_deleted": interactions_deleted},
    }
    return res


async def get_billing_and_pricings(db: Session):

    query = db.query(models.BillingAndPricings)

    billing_and_pricings_all = query.all()
    billing_and_pricings_all = (
        [new_data.to_dict() for new_data in billing_and_pricings_all]
        if billing_and_pricings_all
        else billing_and_pricings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"billing_and_pricings_all": billing_and_pricings_all},
    }
    return res


async def get_billing_and_pricings_id(db: Session, id: int):

    query = db.query(models.BillingAndPricings)
    query = query.filter(and_(models.BillingAndPricings.id == id))

    billing_and_pricings_one = query.first()

    billing_and_pricings_one = (
        (
            billing_and_pricings_one.to_dict()
            if hasattr(billing_and_pricings_one, "to_dict")
            else vars(billing_and_pricings_one)
        )
        if billing_and_pricings_one
        else billing_and_pricings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"billing_and_pricings_one": billing_and_pricings_one},
    }
    return res


async def post_billing_and_pricings(
    db: Session, raw_data: schemas.PostBillingAndPricings
):
    user_id: int = raw_data.user_id
    plan_name: str = raw_data.plan_name
    amount: float = raw_data.amount
    payment_date: str = raw_data.payment_date
    details: str = raw_data.details

    record_to_be_added = {
        "amount": amount,
        "details": details,
        "user_id": user_id,
        "plan_name": plan_name,
        "payment_date": payment_date,
    }
    new_billing_and_pricings = models.BillingAndPricings(**record_to_be_added)
    db.add(new_billing_and_pricings)
    db.commit()
    db.refresh(new_billing_and_pricings)
    billing_and_pricings_inserted_record = new_billing_and_pricings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "billing_and_pricings_inserted_record": billing_and_pricings_inserted_record
        },
    }
    return res


async def put_billing_and_pricings_id(
    db: Session, raw_data: schemas.PutBillingAndPricingsId
):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    plan_name: str = raw_data.plan_name
    amount: float = raw_data.amount
    payment_date: str = raw_data.payment_date
    details: str = raw_data.details

    query = db.query(models.BillingAndPricings)
    query = query.filter(and_(models.BillingAndPricings.id == id))
    billing_and_pricings_edited_record = query.first()

    if billing_and_pricings_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "details": details,
            "user_id": user_id,
            "plan_name": plan_name,
            "payment_date": payment_date,
        }.items():
            setattr(billing_and_pricings_edited_record, key, value)

        db.commit()
        db.refresh(billing_and_pricings_edited_record)

        billing_and_pricings_edited_record = (
            billing_and_pricings_edited_record.to_dict()
            if hasattr(billing_and_pricings_edited_record, "to_dict")
            else vars(billing_and_pricings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "billing_and_pricings_edited_record": billing_and_pricings_edited_record
        },
    }
    return res


async def delete_billing_and_pricings_id(db: Session, id: int):

    query = db.query(models.BillingAndPricings)
    query = query.filter(and_(models.BillingAndPricings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        billing_and_pricings_deleted = record_to_delete.to_dict()
    else:
        billing_and_pricings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"billing_and_pricings_deleted": billing_and_pricings_deleted},
    }
    return res
