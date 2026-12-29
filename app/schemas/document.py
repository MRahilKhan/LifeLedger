from datetime import date, datetime

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    computed_field,
    field_validator
)


class DocumentCreate(BaseModel):
    name: str = Field(min_length=1)
    category_id: int | None = None
    issuer: str | None = None
    issue_date: date | None = None
    expiry_date: date | None = None
    notes: str | None = None

    @field_validator("name")
    @classmethod
    def validate_name(cls, value):
        if not value.strip():
            raise ValueError("Document name cannot be empty")

        return value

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

    @computed_field
    @property
    def expiry_status(self) -> str:
        if self.expiry_date is None:
            return "No Expiry"

        today = date.today()

        if self.expiry_date < today:
            return "Expired"

        if (self.expiry_date - today).days <= 30:
            return "Expiring Soon"

        return "Active"


class DocumentMutationResponse(BaseModel):
    message: str
    document: DocumentResponse


class DocumentDeleteResponse(BaseModel):
    message: str
    deleted_document_id: int