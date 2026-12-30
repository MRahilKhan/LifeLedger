from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database.dependencies import get_db, get_current_user

from app.models.item import Item
from app.models.user import User
from app.models.category import Category

from app.services.reminder_service import (
    generate_document_reminders,
    reschedule_document_reminders
)

from app.schemas.document import (
    DocumentCreate,
    DocumentUpdate,
    DocumentResponse,
    DocumentMutationResponse,
    DocumentDeleteResponse
)


router = APIRouter()


@router.get("/items", response_model=list[DocumentResponse])
def get_items(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    items = db.query(Item).filter(
        Item.user_id == current_user.id
    ).all()

    return items


@router.post("/documents", response_model=DocumentMutationResponse)
def create_document(
    document: DocumentCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if document.category_id is not None:
        category = db.query(Category).filter(
            Category.id == document.category_id,
            Category.user_id == current_user.id
        ).first()

        if not category:
            raise HTTPException(
                status_code=404,
                detail="Category not found for this user"
            )

    new_item = Item(
        user_id=current_user.id,
        **document.model_dump()
    )

    db.add(new_item)
    db.flush()

    generate_document_reminders(db, new_item)

    db.commit()
    db.refresh(new_item)

    return {
        "message": "Document created successfully",
        "document": new_item
    }


@router.patch(
    "/documents/{item_id}",
    response_model=DocumentMutationResponse
)
def update_document(
    item_id: int,
    document: DocumentUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    item = db.query(Item).filter(
        Item.id == item_id,
        Item.user_id == current_user.id
    ).first()

    if not item:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    updates = document.model_dump(exclude_unset=True)

    if not updates:
        raise HTTPException(
            status_code=400,
            detail="No fields provided for update"
        )

    if "name" in updates and (
        updates["name"] is None or not updates["name"].strip()
    ):
        raise HTTPException(
            status_code=422,
            detail="Document name cannot be empty"
        )

    if updates.get("category_id") is not None:
        category = db.query(Category).filter(
            Category.id == updates["category_id"],
            Category.user_id == current_user.id
        ).first()

        if not category:
            raise HTTPException(
                status_code=404,
                detail="Category not found for this user"
            )

    issue_date = updates.get("issue_date", item.issue_date)
    expiry_date = updates.get("expiry_date", item.expiry_date)

    if issue_date and expiry_date and expiry_date <= issue_date:
        raise HTTPException(
            status_code=422,
            detail="Expiry date must be after issue date"
        )

    for field, value in updates.items():
        setattr(item, field, value)

    if "expiry_date" in updates:
        reschedule_document_reminders(db, item)

    item.updated_at = func.current_timestamp()

    db.commit()
    db.refresh(item)

    return {
        "message": "Document updated successfully",
        "document": item
    }


@router.delete(
    "/documents/{item_id}",
    response_model=DocumentDeleteResponse
)
def delete_document(
    item_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    item = db.query(Item).filter(
        Item.id == item_id,
        Item.user_id == current_user.id
    ).first()

    if not item:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    db.delete(item)
    db.commit()

    return {
        "message": "Document deleted successfully",
        "deleted_document_id": item_id
    }