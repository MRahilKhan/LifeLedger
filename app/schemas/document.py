from pydantic import BaseModel, field_validator
from datetime import date
from pydantic import ConfigDict
from datetime import datetime

class DocumentCreate(BaseModel):
    name: str
    category_id: int | None = None
    issuer: str | None = None
    issue_date: date | None = None
    expiry_date: date | None = None
    notes: str | None = None

    @field_validator("expiry_date")
    @classmethod
    def validate_expiry_date(cls, value, info):
        issue_date = info.data.get("issue_date")

        if issue_date and value and value <= issue_date:
            raise ValueError("Expiry date must be after issue date")

        return value


class DocumentUpdate(BaseModel):
    name: str | None = None
    category_id: int | None = None
    issuer: str | None = None
    issue_date: date | None = None
    expiry_date: date | None = None
    notes: str | None = None




class DocumentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    category_id: int | None
    name: str
    issuer: str | None
    issue_date: date | None
    expiry_date: date | None
    notes: str | None
    created_at: datetime | None
    updated_at: datetime | None

class DocumentMutationResponse(BaseModel):
    message: str
    document: DocumentResponse

class DocumentDeleteResponse(BaseModel):
    message: str
    deleted_document_id: int