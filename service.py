from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_credit_transactions(request: Request, db: Session):

    query = db.query(models.CreditTransactions)

    credit_transactions_all = query.all()
    credit_transactions_all = (
        [new_data.to_dict() for new_data in credit_transactions_all]
        if credit_transactions_all
        else credit_transactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"credit_transactions_all": credit_transactions_all},
    }
    return res


async def get_credit_transactions_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.CreditTransactions)
    query = query.filter(and_(models.CreditTransactions.id == id))

    credit_transactions_one = query.first()

    credit_transactions_one = (
        (
            credit_transactions_one.to_dict()
            if hasattr(credit_transactions_one, "to_dict")
            else vars(credit_transactions_one)
        )
        if credit_transactions_one
        else credit_transactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"credit_transactions_one": credit_transactions_one},
    }
    return res


async def get_video_generations(request: Request, db: Session):

    query = db.query(models.VideoGenerations)

    video_generations_all = query.all()
    video_generations_all = (
        [new_data.to_dict() for new_data in video_generations_all]
        if video_generations_all
        else video_generations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"video_generations_all": video_generations_all},
    }
    return res


async def get_video_generations_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.VideoGenerations)
    query = query.filter(and_(models.VideoGenerations.id == id))

    video_generations_one = query.first()

    video_generations_one = (
        (
            video_generations_one.to_dict()
            if hasattr(video_generations_one, "to_dict")
            else vars(video_generations_one)
        )
        if video_generations_one
        else video_generations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"video_generations_one": video_generations_one},
    }
    return res


async def post_video_generations(
    request: Request,
    db: Session,
    raw_data: schemas.PostVideoGenerations,
):
    user_id: Union[int, float] = raw_data.user_id
    style_preset_id: Union[int, float] = raw_data.style_preset_id
    prompt_text: str = raw_data.prompt_text
    video_url: str = raw_data.video_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "video_url": video_url,
        "prompt_text": prompt_text,
        "created_at_dt": created_at_dt,
        "style_preset_id": style_preset_id,
    }
    new_video_generations = models.VideoGenerations(**record_to_be_added)
    db.add(new_video_generations)
    db.commit()
    db.refresh(new_video_generations)
    video_generations_inserted_record = new_video_generations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "video_generations_inserted_record": video_generations_inserted_record
        },
    }
    return res


async def get_users(request: Request, db: Session):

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


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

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


async def get_platform_auth_package_mayson_sso_auth_me(request: Request, db: Session):

    # get auth header

    try:
        auth_header = request.headers.get("authorization").replace("Bearer ", "")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """xWLbyoCW_yBzrkRbK9oC8o_jmPTm6b7g7Ur70LexR5k=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    # profile_data = user_profile["data"]

    try:
        profile_data = user_profile["data"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"user_profile": profile_data},
    }
    return res


async def post_credit_transactions(
    request: Request,
    db: Session,
    raw_data: schemas.PostCreditTransactions,
):
    user_id: Union[int, float] = raw_data.user_id
    amount: Union[int, float] = raw_data.amount
    reason: str = raw_data.reason
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "amount": amount,
        "reason": reason,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
    }
    new_credit_transactions = models.CreditTransactions(**record_to_be_added)
    db.add(new_credit_transactions)
    db.commit()
    db.refresh(new_credit_transactions)
    credit_transactions_inserted_record = new_credit_transactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "credit_transactions_inserted_record": credit_transactions_inserted_record
        },
    }
    return res


async def put_credit_transactions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCreditTransactionsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    amount: Union[int, float] = raw_data.amount
    reason: str = raw_data.reason
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.CreditTransactions)
    query = query.filter(and_(models.CreditTransactions.id == id))
    credit_transactions_edited_record = query.first()

    if credit_transactions_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "reason": reason,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(credit_transactions_edited_record, key, value)

        db.commit()

        db.refresh(credit_transactions_edited_record)

        credit_transactions_edited_record = (
            credit_transactions_edited_record.to_dict()
            if hasattr(credit_transactions_edited_record, "to_dict")
            else vars(credit_transactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "credit_transactions_edited_record": credit_transactions_edited_record
        },
    }
    return res


async def delete_credit_transactions_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.CreditTransactions)
    query = query.filter(and_(models.CreditTransactions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        credit_transactions_deleted = record_to_delete.to_dict()
    else:
        credit_transactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"credit_transactions_deleted": credit_transactions_deleted},
    }
    return res


async def put_video_generations_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutVideoGenerationsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    style_preset_id: Union[int, float] = raw_data.style_preset_id
    prompt_text: str = raw_data.prompt_text
    video_url: str = raw_data.video_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.VideoGenerations)
    query = query.filter(and_(models.VideoGenerations.id == id))
    video_generations_edited_record = query.first()

    if video_generations_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "video_url": video_url,
            "prompt_text": prompt_text,
            "created_at_dt": created_at_dt,
            "style_preset_id": style_preset_id,
        }.items():
            setattr(video_generations_edited_record, key, value)

        db.commit()

        db.refresh(video_generations_edited_record)

        video_generations_edited_record = (
            video_generations_edited_record.to_dict()
            if hasattr(video_generations_edited_record, "to_dict")
            else vars(video_generations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"video_generations_edited_record": video_generations_edited_record},
    }
    return res


async def delete_video_generations_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.VideoGenerations)
    query = query.filter(and_(models.VideoGenerations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        video_generations_deleted = record_to_delete.to_dict()
    else:
        video_generations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"video_generations_deleted": video_generations_deleted},
    }
    return res


async def get_style_presets(request: Request, db: Session):

    query = db.query(models.StylePresets)

    style_presets_all = query.all()
    style_presets_all = (
        [new_data.to_dict() for new_data in style_presets_all]
        if style_presets_all
        else style_presets_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"style_presets_all": style_presets_all},
    }
    return res


async def get_style_presets_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.StylePresets)
    query = query.filter(and_(models.StylePresets.id == id))

    style_presets_one = query.first()

    style_presets_one = (
        (
            style_presets_one.to_dict()
            if hasattr(style_presets_one, "to_dict")
            else vars(style_presets_one)
        )
        if style_presets_one
        else style_presets_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"style_presets_one": style_presets_one},
    }
    return res


async def post_style_presets(
    request: Request,
    db: Session,
    raw_data: schemas.PostStylePresets,
):
    name: str = raw_data.name
    description: str = raw_data.description
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "description": description,
        "created_at_dt": created_at_dt,
    }
    new_style_presets = models.StylePresets(**record_to_be_added)
    db.add(new_style_presets)
    db.commit()
    db.refresh(new_style_presets)
    style_presets_inserted_record = new_style_presets.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"style_presets_inserted_record": style_presets_inserted_record},
    }
    return res


async def put_style_presets_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutStylePresetsId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    description: str = raw_data.description
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.StylePresets)
    query = query.filter(and_(models.StylePresets.id == id))
    style_presets_edited_record = query.first()

    if style_presets_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "description": description,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(style_presets_edited_record, key, value)

        db.commit()

        db.refresh(style_presets_edited_record)

        style_presets_edited_record = (
            style_presets_edited_record.to_dict()
            if hasattr(style_presets_edited_record, "to_dict")
            else vars(style_presets_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"style_presets_edited_record": style_presets_edited_record},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    subscription_tier: str = raw_data.subscription_tier
    credits_remaining: Union[int, float] = raw_data.credits_remaining
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
        "credits_remaining": credits_remaining,
        "subscription_tier": subscription_tier,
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


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    subscription_tier: str = raw_data.subscription_tier
    credits_remaining: Union[int, float] = raw_data.credits_remaining
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
            "credits_remaining": credits_remaining,
            "subscription_tier": subscription_tier,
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


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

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


async def delete_style_presets_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.StylePresets)
    query = query.filter(and_(models.StylePresets.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        style_presets_deleted = record_to_delete.to_dict()
    else:
        style_presets_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"style_presets_deleted": style_presets_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request, db: Session
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJqYXlhd2lja3JhbWFoaXZpbjY1QGdtYWlsLmNvbSIsICJ1c2VyX2lkIjogImMwOTU5Y2YwZGI3NTQ0ZmJiOTYyZmI2M2RkZjg3MmFlIiwgIm9yZ19pZCI6ICJOQSIsICJzdGF0ZSI6ICJzaWdudXAiLCAicm9sZV9uYW1lIjogIk5BIiwgInJvbGVfaWQiOiAiTkEiLCAicGxhbl9pZCI6ICIxMTQiLCAiYWNjb3VudF92ZXJpZmllZCI6ICIxIiwgImFjY291bnRfc3RhdHVzIjogIjAiLCAidXNlcl9uYW1lIjogImhpdmluamF5YXdpY2tyYW1hIiwgInNpZ251cF9xdWVzdGlvbiI6IDAsICJ0b2tlbl9saW1pdCI6IG51bGwsICJ0b2tlbl90eXBlIjogImFjY2VzcyIsICJleHAiOiAxNzc4NTEwOTEyLCAiZXhwaXJ5X3RpbWUiOiAxNzc4NTEwOTEyfaOUQ6f_vEteQHYjiwY_qo5MV1YGmCavI1eIe1EH_9pPu5P3zVF8gpSAp0pUgzhyA5u-epY77SWZNraGtQOyXAI",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_0f24c9150c4641769e54f6a68e8a3e9a",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """xWLbyoCW_yBzrkRbK9oC8o_jmPTm6b7g7Ur70LexR5k="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """xWLbyoCW_yBzrkRbK9oC8o_jmPTm6b7g7Ur70LexR5k="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res
