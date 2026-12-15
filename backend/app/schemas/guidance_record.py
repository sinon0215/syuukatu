from datetime import datetime
from zoneinfo import ZoneInfo

from pydantic import BaseModel, ConfigDict, Field, field_serializer, field_validator, model_validator

JST = ZoneInfo("Asia/Tokyo")


def _normalize_datetime(value: datetime | None) -> datetime | None:
    if value is not None and value.tzinfo is not None:
        return value.astimezone(JST).replace(tzinfo=None)
    return value


class GuidanceRecordCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    guidance_content: str = Field(min_length=1)
    follow_up_required: bool = False
    follow_up_due_at: datetime | None = None
    guidance_date: datetime | None = None

    @field_validator("guidance_content")
    @classmethod
    def trim_guidance_content(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("guidance_contentは必須です")
        return value

    @field_validator("follow_up_due_at", "guidance_date", mode="after")
    @classmethod
    def normalize_record_datetime(cls, value):
        return _normalize_datetime(value)

    @model_validator(mode="after")
    def validate_follow_up(self):
        if "guidance_date" in self.model_fields_set and self.guidance_date is None:
            raise ValueError("guidance_dateにnullは指定できません")
        if not self.follow_up_required and self.follow_up_due_at is not None:
            raise ValueError("follow_up_requiredがfalseの場合、follow_up_due_atは指定できません")
        return self


class GuidanceRecordUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    guidance_content: str | None = Field(default=None, min_length=1)
    follow_up_required: bool | None = None
    follow_up_due_at: datetime | None = None
    guidance_date: datetime | None = None

    @field_validator("guidance_content")
    @classmethod
    def trim_guidance_content(cls, value: str | None) -> str | None:
        if value is None:
            return None
        value = value.strip()
        if not value:
            raise ValueError("guidance_contentは必須です")
        return value

    @field_validator("follow_up_due_at", "guidance_date", mode="after")
    @classmethod
    def normalize_record_datetime(cls, value):
        return _normalize_datetime(value)

    @model_validator(mode="after")
    def validate_update(self):
        if not self.model_fields_set:
            raise ValueError("更新する項目を1つ以上指定してください")
        for key in ("guidance_content", "follow_up_required", "guidance_date"):
            if key in self.model_fields_set and getattr(self, key) is None:
                raise ValueError(f"{key}にnullは指定できません")
        if self.follow_up_required is False and self.follow_up_due_at is not None:
            raise ValueError("follow_up_requiredがfalseの場合、follow_up_due_atは指定できません")
        return self


class GuidanceRecordResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    student_id: int
    teacher_id: int
    teacher_name: str
    guidance_content: str
    follow_up_required: bool
    follow_up_due_at: datetime | None
    guidance_date: datetime
    created_at: datetime
    updated_at: datetime

    @field_serializer("follow_up_due_at", "guidance_date", "created_at", "updated_at")
    def serialize_datetime(self, value: datetime | None) -> str | None:
        if value is None:
            return None
        if value.tzinfo is None:
            value = value.replace(tzinfo=JST)
        return value.isoformat()
