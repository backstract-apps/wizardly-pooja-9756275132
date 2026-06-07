from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Activities(BaseModel):
    user_id: int
    category_id: Optional[Union[int, float]]=None
    title: str
    notes: Optional[str]=None
    start_time_dt: Any
    duration_minutes: int
    priority: str
    is_recurring: int
    recurrence_rule: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadActivities(BaseModel):
    user_id: int
    category_id: Optional[Union[int, float]]=None
    title: str
    notes: Optional[str]=None
    start_time_dt: Any
    duration_minutes: int
    priority: str
    is_recurring: int
    recurrence_rule: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Categories(BaseModel):
    user_id: int
    name: str
    color: str
    icon: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCategories(BaseModel):
    user_id: int
    name: str
    color: str
    icon: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class NotificationLog(BaseModel):
    user_id: int
    activity_id: Optional[Union[int, float]]=None
    reminder_id: Optional[Union[int, float]]=None
    title: str
    body: Optional[str]=None
    is_read: int
    is_dismissed: int
    sent_at_dt: Any
    created_at_dt: Optional[Any]=None


class ReadNotificationLog(BaseModel):
    user_id: int
    activity_id: Optional[Union[int, float]]=None
    reminder_id: Optional[Union[int, float]]=None
    title: str
    body: Optional[str]=None
    is_read: int
    is_dismissed: int
    sent_at_dt: Any
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Reminders(BaseModel):
    activity_id: int
    remind_at_dt: Any
    is_sent: int
    created_at_dt: Optional[Any]=None


class ReadReminders(BaseModel):
    activity_id: int
    remind_at_dt: Any
    is_sent: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserSettings(BaseModel):
    user_id: int
    theme: str
    notifications_enabled: int
    default_calendar_view: str
    pwa_install_dismissed: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadUserSettings(BaseModel):
    user_id: int
    theme: str
    notifications_enabled: int
    default_calendar_view: str
    pwa_install_dismissed: int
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




class PostCategories(BaseModel):
    user_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=100)
    color: str = Field(..., max_length=20)
    icon: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutRemindersId(BaseModel):
    id: str = Field(..., max_length=100)
    activity_id: int = Field(...)
    remind_at_dt: str = Field(..., max_length=100)
    is_sent: int = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostReminders(BaseModel):
    activity_id: Union[int, float] = Field(...)
    remind_at_dt: str = Field(..., max_length=100)
    is_sent: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostActivities(BaseModel):
    user_id: Union[int, float] = Field(...)
    category_id: Optional[Union[int, float]]=None
    title: str = Field(..., max_length=200)
    notes: Optional[str]=None
    start_time_dt: str = Field(..., max_length=100)
    duration_minutes: Union[int, float] = Field(...)
    priority: str = Field(..., max_length=10)
    is_recurring: Union[int, float] = Field(...)
    recurrence_rule: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutActivitiesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    category_id: Optional[Union[int, float]]=None
    title: str = Field(..., max_length=200)
    notes: Optional[str]=None
    start_time_dt: str = Field(..., max_length=100)
    duration_minutes: Union[int, float] = Field(...)
    priority: str = Field(..., max_length=10)
    is_recurring: Union[int, float] = Field(...)
    recurrence_rule: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserSettings(BaseModel):
    user_id: Union[int, float] = Field(...)
    theme: str = Field(..., max_length=50)
    notifications_enabled: Union[int, float] = Field(...)
    default_calendar_view: str = Field(..., max_length=10)
    pwa_install_dismissed: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserSettingsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    theme: str = Field(..., max_length=50)
    notifications_enabled: Union[int, float] = Field(...)
    default_calendar_view: str = Field(..., max_length=10)
    pwa_install_dismissed: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostNotificationLog(BaseModel):
    user_id: Union[int, float] = Field(...)
    activity_id: Optional[Union[int, float]]=None
    reminder_id: Optional[Union[int, float]]=None
    title: str = Field(..., max_length=200)
    body: Optional[str]=None
    is_read: Union[int, float] = Field(...)
    is_dismissed: Union[int, float] = Field(...)
    sent_at_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotificationLogId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    activity_id: Optional[Union[int, float]]=None
    reminder_id: Optional[Union[int, float]]=None
    title: str = Field(..., max_length=200)
    body: Optional[str]=None
    is_read: Union[int, float] = Field(...)
    is_dismissed: Union[int, float] = Field(...)
    sent_at_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCategoriesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=100)
    color: str = Field(..., max_length=20)
    icon: Optional[str]=None
    created_at_dt: Optional[str]=None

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



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for get_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRemindersIdQueryParams(BaseModel):
    """Query parameter validation for get_reminders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRemindersIdQueryParams(BaseModel):
    """Query parameter validation for delete_reminders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetActivitiesIdQueryParams(BaseModel):
    """Query parameter validation for get_activities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserSettingsIdQueryParams(BaseModel):
    """Query parameter validation for get_user_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserSettingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteActivitiesIdQueryParams(BaseModel):
    """Query parameter validation for delete_activities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNotificationLogIdQueryParams(BaseModel):
    """Query parameter validation for get_notification_log_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNotificationLogIdQueryParams(BaseModel):
    """Query parameter validation for delete_notification_log_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_categories_id"""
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
