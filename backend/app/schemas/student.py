from datetime import datetime

from pydantic import BaseModel, ConfigDict


class StudentScheduleResponse(BaseModel):
    id: int
    application_id: int
    company_name: str
    event_type: str
    event_type_label: str
    title: str
    scheduled_at: datetime
    end_at: datetime | None
    location: str | None
    status: str


class StudentGuidanceRecordResponse(BaseModel):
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
