from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def post_inquiries(db: Session, raw_data: schemas.PostInquiries):
    user_id: int = raw_data.user_id
    parking_lot_id: int = raw_data.parking_lot_id
    sender_email: str = raw_data.sender_email
    subject: str = raw_data.subject
    message: str = raw_data.message
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "status": status,
        "message": message,
        "subject": subject,
        "user_id": user_id,
        "created_at": created_at,
        "sender_email": sender_email,
        "parking_lot_id": parking_lot_id,
    }
    new_inquiries = models.Inquiries(**record_to_be_added)
    db.add(new_inquiries)
    db.commit()
    db.refresh(new_inquiries)
    inquiries_inserted_record = new_inquiries.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inquiries_inserted_record": inquiries_inserted_record},
    }
    return res


async def get_inquiries(db: Session):

    query = db.query(models.Inquiries)

    inquiries_all = query.all()
    inquiries_all = (
        [new_data.to_dict() for new_data in inquiries_all]
        if inquiries_all
        else inquiries_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inquiries_all": inquiries_all},
    }
    return res


async def get_inquiries_id(db: Session, id: int):

    query = db.query(models.Inquiries)
    query = query.filter(and_(models.Inquiries.id == id))

    inquiries_one = query.first()

    inquiries_one = (
        (
            inquiries_one.to_dict()
            if hasattr(inquiries_one, "to_dict")
            else vars(inquiries_one)
        )
        if inquiries_one
        else inquiries_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inquiries_one": inquiries_one},
    }
    return res


async def get_parking_lots(db: Session):

    query = db.query(models.ParkingLots)

    parking_lots_all = query.all()
    parking_lots_all = (
        [new_data.to_dict() for new_data in parking_lots_all]
        if parking_lots_all
        else parking_lots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_all": parking_lots_all},
    }
    return res


async def get_parking_lots_id(db: Session, id: int):

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.id == id))

    parking_lots_one = query.first()

    parking_lots_one = (
        (
            parking_lots_one.to_dict()
            if hasattr(parking_lots_one, "to_dict")
            else vars(parking_lots_one)
        )
        if parking_lots_one
        else parking_lots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_one": parking_lots_one},
    }
    return res


async def post_parking_lots(db: Session, raw_data: schemas.PostParkingLots):
    operator_id: int = raw_data.operator_id
    name: str = raw_data.name
    address: str = raw_data.address
    latitude: float = raw_data.latitude
    longitude: float = raw_data.longitude
    pricing_hourly: float = raw_data.pricing_hourly
    is_covered: int = raw_data.is_covered
    has_ev_charging: int = raw_data.has_ev_charging
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "name": name,
        "address": address,
        "latitude": latitude,
        "longitude": longitude,
        "created_at": created_at,
        "is_covered": is_covered,
        "updated_at": updated_at,
        "operator_id": operator_id,
        "pricing_hourly": pricing_hourly,
        "has_ev_charging": has_ev_charging,
    }
    new_parking_lots = models.ParkingLots(**record_to_be_added)
    db.add(new_parking_lots)
    db.commit()
    db.refresh(new_parking_lots)
    parking_lots_inserted_record = new_parking_lots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_inserted_record": parking_lots_inserted_record},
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
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    is_verified: int = raw_data.is_verified
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "role": role,
        "email": email,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "is_verified": is_verified,
        "password_hash": password_hash,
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


async def get_reviews_id(db: Session, id: int):

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))

    reviews_one = query.first()

    reviews_one = (
        (
            reviews_one.to_dict()
            if hasattr(reviews_one, "to_dict")
            else vars(reviews_one)
        )
        if reviews_one
        else reviews_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_one": reviews_one},
    }
    return res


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


async def post_reviews(db: Session, raw_data: schemas.PostReviews):
    user_id: int = raw_data.user_id
    parking_lot_id: int = raw_data.parking_lot_id
    rating: int = raw_data.rating
    content: str = raw_data.content
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "rating": rating,
        "content": content,
        "user_id": user_id,
        "created_at": created_at,
        "parking_lot_id": parking_lot_id,
    }
    new_reviews = models.Reviews(**record_to_be_added)
    db.add(new_reviews)
    db.commit()
    db.refresh(new_reviews)
    reviews_inserted_record = new_reviews.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_inserted_record": reviews_inserted_record},
    }
    return res


async def delete_reviews_id(db: Session, id: int):

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        reviews_deleted = record_to_delete.to_dict()
    else:
        reviews_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_deleted": reviews_deleted},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    is_verified: int = raw_data.is_verified
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "is_verified": is_verified,
            "password_hash": password_hash,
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


async def get_reviews(db: Session):

    query = db.query(models.Reviews)

    reviews_all = query.all()
    reviews_all = (
        [new_data.to_dict() for new_data in reviews_all] if reviews_all else reviews_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_all": reviews_all},
    }
    return res


async def put_parking_lots_id(db: Session, raw_data: schemas.PutParkingLotsId):
    id: int = raw_data.id
    operator_id: int = raw_data.operator_id
    name: str = raw_data.name
    address: str = raw_data.address
    latitude: float = raw_data.latitude
    longitude: float = raw_data.longitude
    pricing_hourly: float = raw_data.pricing_hourly
    is_covered: int = raw_data.is_covered
    has_ev_charging: int = raw_data.has_ev_charging
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.id == id))
    parking_lots_edited_record = query.first()

    if parking_lots_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "address": address,
            "latitude": latitude,
            "longitude": longitude,
            "created_at": created_at,
            "is_covered": is_covered,
            "updated_at": updated_at,
            "operator_id": operator_id,
            "pricing_hourly": pricing_hourly,
            "has_ev_charging": has_ev_charging,
        }.items():
            setattr(parking_lots_edited_record, key, value)

        db.commit()
        db.refresh(parking_lots_edited_record)

        parking_lots_edited_record = (
            parking_lots_edited_record.to_dict()
            if hasattr(parking_lots_edited_record, "to_dict")
            else vars(parking_lots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_edited_record": parking_lots_edited_record},
    }
    return res


async def delete_inquiries_id(db: Session, id: int):

    query = db.query(models.Inquiries)
    query = query.filter(and_(models.Inquiries.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        inquiries_deleted = record_to_delete.to_dict()
    else:
        inquiries_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inquiries_deleted": inquiries_deleted},
    }
    return res


async def delete_parking_lots_id(db: Session, id: int):

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_lots_deleted = record_to_delete.to_dict()
    else:
        parking_lots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_deleted": parking_lots_deleted},
    }
    return res


async def put_inquiries_id(db: Session, raw_data: schemas.PutInquiriesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    parking_lot_id: int = raw_data.parking_lot_id
    sender_email: str = raw_data.sender_email
    subject: str = raw_data.subject
    message: str = raw_data.message
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Inquiries)
    query = query.filter(and_(models.Inquiries.id == id))
    inquiries_edited_record = query.first()

    if inquiries_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "message": message,
            "subject": subject,
            "user_id": user_id,
            "created_at": created_at,
            "sender_email": sender_email,
            "parking_lot_id": parking_lot_id,
        }.items():
            setattr(inquiries_edited_record, key, value)

        db.commit()
        db.refresh(inquiries_edited_record)

        inquiries_edited_record = (
            inquiries_edited_record.to_dict()
            if hasattr(inquiries_edited_record, "to_dict")
            else vars(inquiries_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inquiries_edited_record": inquiries_edited_record},
    }
    return res


async def put_reviews_id(db: Session, raw_data: schemas.PutReviewsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    parking_lot_id: int = raw_data.parking_lot_id
    rating: int = raw_data.rating
    content: str = raw_data.content
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))
    reviews_edited_record = query.first()

    if reviews_edited_record:
        for key, value in {
            "id": id,
            "rating": rating,
            "content": content,
            "user_id": user_id,
            "created_at": created_at,
            "parking_lot_id": parking_lot_id,
        }.items():
            setattr(reviews_edited_record, key, value)

        db.commit()
        db.refresh(reviews_edited_record)

        reviews_edited_record = (
            reviews_edited_record.to_dict()
            if hasattr(reviews_edited_record, "to_dict")
            else vars(reviews_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_edited_record": reviews_edited_record},
    }
    return res
