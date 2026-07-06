from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class ParkingLots(BaseModel):
    owner_user_id: Optional[Union[int, float]]=None
    name: str
    address: str
    latitude: Optional[float]=None
    longitude: Optional[float]=None
    total_spots: int
    available_spots: int
    hourly_rate: float
    peak_rate: Optional[float]=None
    operating_hours: Optional[str]=None
    amenities: Optional[str]=None
    photos: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    average_rating: Optional[float]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadParkingLots(BaseModel):
    owner_user_id: Optional[Union[int, float]]=None
    name: str
    address: str
    latitude: Optional[float]=None
    longitude: Optional[float]=None
    total_spots: int
    available_spots: int
    hourly_rate: float
    peak_rate: Optional[float]=None
    operating_hours: Optional[str]=None
    amenities: Optional[str]=None
    photos: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    average_rating: Optional[float]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Payments(BaseModel):
    reservation_id: Optional[Union[int, float]]=None
    amount: float
    payment_method: str
    payment_status: str
    transaction_id: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadPayments(BaseModel):
    reservation_id: Optional[Union[int, float]]=None
    amount: float
    payment_method: str
    payment_status: str
    transaction_id: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Reservations(BaseModel):
    driver_user_id: Optional[Union[int, float]]=None
    lot_id: Optional[Union[int, float]]=None
    start_time_dt: Any
    end_time_dt: Any
    total_price: float
    status: str
    payment_status: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadReservations(BaseModel):
    driver_user_id: Optional[Union[int, float]]=None
    lot_id: Optional[Union[int, float]]=None
    start_time_dt: Any
    end_time_dt: Any
    total_price: float
    status: str
    payment_status: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Reviews(BaseModel):
    driver_user_id: Optional[Union[int, float]]=None
    lot_id: Optional[Union[int, float]]=None
    rating: int
    comment: Optional[str]=None
    operator_response: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadReviews(BaseModel):
    driver_user_id: Optional[Union[int, float]]=None
    lot_id: Optional[Union[int, float]]=None
    rating: int
    comment: Optional[str]=None
    operator_response: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    phone: Optional[str]=None
    profile_photo_url: Optional[str]=None
    role: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadUserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    phone: Optional[str]=None
    profile_photo_url: Optional[str]=None
    role: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostParkingLots(BaseModel):
    owner_user_id: Optional[Union[int, float]]=None
    name: str = Field(..., max_length=100)
    address: str = Field(..., max_length=100)
    latitude: Optional[Any]=None
    longitude: Optional[Any]=None
    total_spots: Union[int, float] = Field(...)
    available_spots: Union[int, float] = Field(...)
    hourly_rate: Any = Field(...)
    peak_rate: Optional[Any]=None
    operating_hours: Optional[str]=None
    amenities: Optional[str]=None
    photos: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    average_rating: Optional[Any]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingLotsId(BaseModel):
    id: str = Field(..., max_length=100)
    owner_user_id: Optional[Union[int, float]]=None
    name: str = Field(..., max_length=100)
    address: str = Field(..., max_length=100)
    latitude: Optional[Any]=None
    longitude: Optional[Any]=None
    total_spots: Union[int, float] = Field(...)
    available_spots: Union[int, float] = Field(...)
    hourly_rate: Any = Field(...)
    peak_rate: Optional[Any]=None
    operating_hours: Optional[str]=None
    amenities: Optional[str]=None
    photos: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    average_rating: Optional[Any]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostReservations(BaseModel):
    driver_user_id: Optional[Union[int, float]]=None
    lot_id: Optional[Union[int, float]]=None
    start_time_dt: str = Field(..., max_length=100)
    end_time_dt: str = Field(..., max_length=100)
    total_price: Any = Field(...)
    status: str = Field(..., max_length=20)
    payment_status: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReservationsId(BaseModel):
    id: str = Field(..., max_length=100)
    driver_user_id: Optional[Union[int, float]]=None
    lot_id: Optional[Union[int, float]]=None
    start_time_dt: str = Field(..., max_length=100)
    end_time_dt: str = Field(..., max_length=100)
    total_price: Any = Field(...)
    status: str = Field(..., max_length=20)
    payment_status: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostReviews(BaseModel):
    driver_user_id: Optional[Union[int, float]]=None
    lot_id: Optional[Union[int, float]]=None
    rating: Union[int, float] = Field(...)
    comment: Optional[str]=None
    operator_response: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReviewsId(BaseModel):
    id: str = Field(..., max_length=100)
    driver_user_id: Optional[Union[int, float]]=None
    lot_id: Optional[Union[int, float]]=None
    rating: Union[int, float] = Field(...)
    comment: Optional[str]=None
    operator_response: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPayments(BaseModel):
    reservation_id: Optional[Union[int, float]]=None
    amount: Any = Field(...)
    payment_method: str = Field(..., max_length=50)
    payment_status: str = Field(..., max_length=20)
    transaction_id: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPaymentsId(BaseModel):
    id: str = Field(..., max_length=100)
    reservation_id: Optional[Union[int, float]]=None
    amount: Any = Field(...)
    payment_method: str = Field(..., max_length=50)
    payment_status: str = Field(..., max_length=20)
    transaction_id: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    phone: Optional[str]=None
    profile_photo_url: Optional[str]=None
    role: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    phone: Optional[str]=None
    profile_photo_url: Optional[str]=None
    role: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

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

class GetParkingLotsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReservationsIdQueryParams(BaseModel):
    """Query parameter validation for get_reservations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReservationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reservations_id"""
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


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPaymentsIdQueryParams(BaseModel):
    """Query parameter validation for get_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePaymentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingLotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
