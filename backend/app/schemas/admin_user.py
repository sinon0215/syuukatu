from pydantic import BaseModel, ConfigDict, EmailStr, Field, model_validator


class AdminUserCreate(BaseModel):
    login_id: str = Field(min_length=3, max_length=100, pattern=r"^[A-Za-z0-9._-]+$")
    email: EmailStr | None = None
    full_name: str = Field(min_length=1, max_length=100)
    role: str = Field(pattern=r"^(student|teacher)$")
    class_id: int | None = Field(default=None, gt=0)
    class_ids: list[int] = Field(default_factory=list)
    initial_password: str = Field(min_length=10, max_length=128)

    @model_validator(mode="after")
    def validate_class_assignment(self):
        if self.role == "student" and self.class_id is None:
            raise ValueError("学生アカウントにはclass_idが必要です")
        if self.role == "teacher" and self.class_id is not None:
            raise ValueError("教員のクラス所属にはclass_idsを使用してください")
        if len(set(self.class_ids)) != len(self.class_ids):
            raise ValueError("class_idsに重複があります")
        if self.role != "teacher" and self.class_ids:
            raise ValueError("class_idsを指定できるのは教員のみです")
        return self


class AdminUserUpdate(BaseModel):
    email: EmailStr | None = None
    full_name: str | None = Field(default=None, min_length=1, max_length=100)
    class_id: int | None = Field(default=None, gt=0)
    class_ids: list[int] | None = None


class AdminUserStatusUpdate(BaseModel):
    account_status: str = Field(pattern=r"^(active|inactive)$")


class AdminUserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    class_id: int | None
    login_id: str
    email: str | None
    full_name: str
    role: str
    account_status: str
    must_change_password: bool
    created_by_user_id: int | None
