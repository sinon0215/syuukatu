from datetime import datetime

from pydantic import BaseModel


class TeacherStudentRow(BaseModel):
    student_id: int
    full_name: str
    login_id: str
    account_status: str
    application_count: int
    active_application_count: int
    offered_count: int
    latest_status: str | None
    last_activity_at: datetime | None
    inactive_days: int
    needs_follow_up: bool
    follow_up_reasons: list[str]


class FollowUpStudentRow(TeacherStudentRow):
    pass


class TeacherScheduleRow(BaseModel):
    event_id: int
    student_id: int
    student_name: str
    application_id: int
    company_name: str
    event_type: str
    event_type_label: str
    title: str
    scheduled_at: datetime
    end_at: datetime | None
    location: str | None


class TeacherStudentApplication(BaseModel):
    id: int
    company_id: int
    company_name: str
    position_name: str | None
    status: str
    applied_at: str | None
    notes: str | None
    events: list[dict]
    memos: list[dict]


class TeacherStudentDetail(BaseModel):
    student: dict
    applications: list[TeacherStudentApplication]
