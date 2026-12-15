from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_serializer, field_validator
from zoneinfo import ZoneInfo


JST = ZoneInfo("Asia/Tokyo")


class CompanyCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    company_name: str = Field(min_length=1, max_length=200)
    industry: str | None = Field(default=None, max_length=100)
    location: str | None = Field(default=None, max_length=255)
    website: str | None = Field(default=None, max_length=500)
    description: str | None = None

    @field_validator("company_name")
    @classmethod
    def trim_company_name(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("company_nameは必須です")
        return value


class CompanyResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    company_name: str
    industry: str | None
    location: str | None
    website: str | None
    description: str | None
    created_by: int | None
    created_at: datetime
    updated_at: datetime

    @field_serializer("created_at", "updated_at")
    def serialize_datetime(self, value: datetime) -> str:
        if value.tzinfo is None:
            value = value.replace(tzinfo=JST)
        return value.isoformat()
