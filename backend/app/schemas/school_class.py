from pydantic import BaseModel, ConfigDict


class SchoolClassResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    class_name: str
    school_year: int
