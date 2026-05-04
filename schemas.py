from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    subscription_tier: Optional[str]=None
    credits_remaining: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    subscription_tier: Optional[str]=None
    credits_remaining: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class StylePresets(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadStylePresets(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class VideoGenerations(BaseModel):
    user_id: Optional[Union[int, float]]=None
    style_preset_id: Optional[Union[int, float]]=None
    prompt_text: Optional[str]=None
    video_url: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadVideoGenerations(BaseModel):
    user_id: Optional[Union[int, float]]=None
    style_preset_id: Optional[Union[int, float]]=None
    prompt_text: Optional[str]=None
    video_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class CreditTransactions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    amount: Optional[Union[int, float]]=None
    reason: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCreditTransactions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    amount: Optional[Union[int, float]]=None
    reason: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostVideoGenerations(BaseModel):
    user_id: Optional[Union[int, float]]=None
    style_preset_id: Optional[Union[int, float]]=None
    prompt_text: Optional[str]=None
    video_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCreditTransactions(BaseModel):
    user_id: Optional[int]=None
    amount: Optional[int]=None
    reason: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCreditTransactionsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    amount: Optional[Union[int, float]]=None
    reason: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutVideoGenerationsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    style_preset_id: Optional[Union[int, float]]=None
    prompt_text: Optional[str]=None
    video_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostStylePresets(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutStylePresetsId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    description: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    subscription_tier: Optional[str]=None
    credits_remaining: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    subscription_tier: Optional[str]=None
    credits_remaining: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetCreditTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for get_credit_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetVideoGenerationsIdQueryParams(BaseModel):
    """Query parameter validation for get_video_generations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCreditTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_credit_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteVideoGenerationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_video_generations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetStylePresetsIdQueryParams(BaseModel):
    """Query parameter validation for get_style_presets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteStylePresetsIdQueryParams(BaseModel):
    """Query parameter validation for delete_style_presets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
