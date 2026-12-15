from datetime import date, datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator, field_serializer, model_validator
from zoneinfo import ZoneInfo


ApplicationStatus = Literal[
    "interested", "applied", "document_screening", "aptitude_test",
    "first_interview", "second_interview", "final_interview",
    "offered", "rejected", "withdrawn",
]
EventType = Literal["company_session", "document_deadline", "aptitude_test", "interview", "other"]
EventStatus = Literal["scheduled", "completed", "cancelled"]
JST = ZoneInfo("Asia/Tokyo")


def _normalize_datetime(value: datetime | None) -> datetime | None:
    if value is not None and value.tzinfo is not None:
        return value.astimezone(JST).replace(tzinfo=None)
    return value


class ApplicationCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    company_id: int = Field(gt=0)
    position_name: str | None = Field(default=None, max_length=150)
    status: ApplicationStatus = "interested"
    applied_at: date | None = None
    notes: str | None = None


class ApplicationUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    company_id: int | None = Field(default=None, gt=0)
    position_name: str | None = Field(default=None, max_length=150)
    status: ApplicationStatus | None = None
    applied_at: date | None = None
    notes: str | None = None

    @model_validator(mode="after")
    def require_at_least_one_field(self):
        if not self.model_fields_set:
            raise ValueError("更新する項目を1つ以上指定してください")
        for key in ("company_id", "status"):
            if key in self.model_fields_set and getattr(self, key) is None:
                raise ValueError(f"{key}にnullは指定できません")
        return self


class ApplicationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    student_id: int
    company_id: int
    company_name: str
    position_name: str | None
    status: str
    applied_at: date | None
    notes: str | None
    created_at: datetime
    updated_at: datetime

    @field_serializer("created_at", "updated_at")
    def serialize_datetime(self, value: datetime) -> str:
        if value.tzinfo is None:
            value = value.replace(tzinfo=JST)
        return value.isoformat()


class SelectionEventCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    event_type: EventType = "other"
    title: str = Field(min_length=1, max_length=200)
    scheduled_at: datetime
    end_at: datetime | None = None
    location: str | None = Field(default=None, max_length=255)
    event_notes: str | None = None
    reminder_minutes_before: int = Field(default=60, ge=0, le=4_294_967_295)
    status: EventStatus = "scheduled"

    @field_validator("title")
    @classmethod
    def trim_event_title(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("titleは必須です")
        return value

    @field_validator("scheduled_at", "end_at", mode="after")
    @classmethod
    def normalize_event_datetime(cls, value):
        return _normalize_datetime(value)

    @model_validator(mode="after")
    def validate_event_period(self):
        if self.end_at is not None and self.end_at < self.scheduled_at:
            raise ValueError("end_atはscheduled_at以降を指定してください")
        return self


class SelectionEventUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    event_type: EventType | None = None
    title: str | None = Field(default=None, min_length=1, max_length=200)
    scheduled_at: datetime | None = None
    end_at: datetime | None = None
    location: str | None = Field(default=None, max_length=255)
    event_notes: str | None = None
    reminder_minutes_before: int | None = Field(default=None, ge=0, le=4_294_967_295)
    status: EventStatus | None = None

    @field_validator("title")
    @classmethod
    def trim_event_title(cls, value: str | None) -> str | None:
        if value is None:
            return None
        value = value.strip()
        if not value:
            raise ValueError("titleは必須です")
        return value

    @field_validator("scheduled_at", "end_at", mode="after")
    @classmethod
    def normalize_event_datetime(cls, value):
        return _normalize_datetime(value)

    @model_validator(mode="after")
    def require_at_least_one_field(self):
        if not self.model_fields_set:
            raise ValueError("更新する項目を1つ以上指定してください")
        for key in ("event_type", "title", "scheduled_at", "reminder_minutes_before", "status"):
            if key in self.model_fields_set and getattr(self, key) is None:
                raise ValueError(f"{key}にnullは指定できません")
        return self


class SelectionEventResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    application_id: int
    event_type: str
    title: str
    scheduled_at: datetime
    end_at: datetime | None
    location: str | None
    event_notes: str | None
    reminder_minutes_before: int
    status: str
    created_at: datetime
    updated_at: datetime

    @field_serializer("scheduled_at", "end_at", "created_at", "updated_at")
    def serialize_datetime(self, value: datetime | None) -> str | None:
        if value is None:
            return None
        if value.tzinfo is None:
            value = value.replace(tzinfo=JST)
        return value.isoformat()


class SelectionMemoCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    event_id: int | None = Field(default=None, gt=0)
    memo_content: str | None = None
    reflection: str | None = None
    next_action: str | None = None


class SelectionMemoUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    event_id: int | None = Field(default=None, gt=0)
    memo_content: str | None = None
    reflection: str | None = None
    next_action: str | None = None

    @model_validator(mode="after")
    def require_at_least_one_field(self):
        if not self.model_fields_set:
            raise ValueError("更新する項目を1つ以上指定してください")
        return self


class SelectionMemoResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    application_id: int
    event_id: int | None
    student_id: int
    memo_content: str | None
    reflection: str | None
    next_action: str | None
    created_at: datetime
    updated_at: datetime

    @field_serializer("created_at", "updated_at")
    def serialize_datetime(self, value: datetime) -> str:
        if value.tzinfo is None:
            value = value.replace(tzinfo=JST)
        return value.isoformat()
