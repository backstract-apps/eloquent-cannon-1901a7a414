from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class ParkingLots(BaseModel):
    operator_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    latitude: Optional[float]=None
    longitude: Optional[float]=None
    pricing_hourly: Optional[float]=None
    is_covered: Optional[int]=None
    has_ev_charging: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadParkingLots(BaseModel):
    operator_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    latitude: Optional[float]=None
    longitude: Optional[float]=None
    pricing_hourly: Optional[float]=None
    is_covered: Optional[int]=None
    has_ev_charging: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Inquiries(BaseModel):
    user_id: Optional[int]=None
    parking_lot_id: Optional[int]=None
    sender_email: Optional[str]=None
    subject: Optional[str]=None
    message: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadInquiries(BaseModel):
    user_id: Optional[int]=None
    parking_lot_id: Optional[int]=None
    sender_email: Optional[str]=None
    subject: Optional[str]=None
    message: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Reviews(BaseModel):
    user_id: Optional[int]=None
    parking_lot_id: Optional[int]=None
    rating: Optional[int]=None
    content: Optional[str]=None
    created_at: Optional[Any]=None


class ReadReviews(BaseModel):
    user_id: Optional[int]=None
    parking_lot_id: Optional[int]=None
    rating: Optional[int]=None
    content: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostInquiries(BaseModel):
    user_id: Optional[int]=None
    parking_lot_id: Optional[int]=None
    sender_email: Optional[str]=None
    subject: Optional[str]=None
    message: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingLots(BaseModel):
    operator_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    latitude: Optional[Any]=None
    longitude: Optional[Any]=None
    pricing_hourly: Optional[Any]=None
    is_covered: Optional[int]=None
    has_ev_charging: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostReviews(BaseModel):
    user_id: Optional[int]=None
    parking_lot_id: Optional[int]=None
    rating: Optional[int]=None
    content: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingLotsId(BaseModel):
    id: int = Field(...)
    operator_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    latitude: Optional[Any]=None
    longitude: Optional[Any]=None
    pricing_hourly: Optional[Any]=None
    is_covered: Optional[int]=None
    has_ev_charging: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutInquiriesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    parking_lot_id: Optional[int]=None
    sender_email: Optional[str]=None
    subject: Optional[str]=None
    message: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutReviewsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    parking_lot_id: Optional[int]=None
    rating: Optional[int]=None
    content: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetInquiriesIdQueryParams(BaseModel):
    """Query parameter validation for get_inquiries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetParkingLotsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReviewsIdQueryParams(BaseModel):
    """Query parameter validation for get_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReviewsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteInquiriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_inquiries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingLotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
