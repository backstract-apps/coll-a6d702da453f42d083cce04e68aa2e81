from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    name: Optional[str]=None
    login_details: Optional[str]=None
    personal_info: Optional[str]=None


class ReadUsers(BaseModel):
    name: Optional[str]=None
    login_details: Optional[str]=None
    personal_info: Optional[str]=None
    class Config:
        from_attributes = True


class Pictures(BaseModel):
    user_id: Optional[int]=None
    image_url: Optional[str]=None
    posted_at: Optional[Any]=None
    description: Optional[str]=None


class ReadPictures(BaseModel):
    user_id: Optional[int]=None
    image_url: Optional[str]=None
    posted_at: Optional[Any]=None
    description: Optional[str]=None
    class Config:
        from_attributes = True


class Interactions(BaseModel):
    acting_user_id: Optional[int]=None
    picture_id: Optional[int]=None
    target_user_id: Optional[int]=None
    type: Optional[str]=None
    created_at: Optional[Any]=None


class ReadInteractions(BaseModel):
    acting_user_id: Optional[int]=None
    picture_id: Optional[int]=None
    target_user_id: Optional[int]=None
    type: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class BillingAndPricings(BaseModel):
    user_id: Optional[int]=None
    plan_name: Optional[str]=None
    amount: Optional[float]=None
    payment_date: Optional[Any]=None
    details: Optional[str]=None


class ReadBillingAndPricings(BaseModel):
    user_id: Optional[int]=None
    plan_name: Optional[str]=None
    amount: Optional[float]=None
    payment_date: Optional[Any]=None
    details: Optional[str]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    name: Optional[str]=None
    login_details: Optional[str]=None
    personal_info: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    login_details: Optional[str]=None
    personal_info: Optional[str]=None

    class Config:
        from_attributes = True



class PostPictures(BaseModel):
    user_id: Optional[int]=None
    image_url: Optional[str]=None
    posted_at: Optional[str]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True



class PutPicturesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    image_url: Optional[str]=None
    posted_at: Optional[str]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True



class PostInteractions(BaseModel):
    acting_user_id: Optional[int]=None
    picture_id: Optional[int]=None
    target_user_id: Optional[int]=None
    type: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutInteractionsId(BaseModel):
    id: Optional[int]=None
    acting_user_id: Optional[int]=None
    picture_id: Optional[int]=None
    target_user_id: Optional[int]=None
    type: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostBillingAndPricings(BaseModel):
    user_id: Optional[int]=None
    plan_name: Optional[str]=None
    amount: Optional[Any]=None
    payment_date: Optional[str]=None
    details: Optional[str]=None

    class Config:
        from_attributes = True



class PutBillingAndPricingsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    plan_name: Optional[str]=None
    amount: Optional[Any]=None
    payment_date: Optional[str]=None
    details: Optional[str]=None

    class Config:
        from_attributes = True

