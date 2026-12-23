"""CRUD router for items (requires authentication)."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_active_user, get_db
from app.db.crud import (
    count_items,
    create_item,
    delete_item,
    get_item,
    get_items,
    update_item,
)
from app.models.user import User
from app.schemas.item import ItemCreate, ItemResponse, ItemUpdate, PaginatedResponse

router = APIRouter(prefix="", tags=["items"])


@router.get("/items", response_model=PaginatedResponse[ItemResponse])
def list_items(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
) -> PaginatedResponse[ItemResponse]:
    skip = (page - 1) * page_size
    items = get_items(db, skip=skip, limit=page_size, owner_id=current_user.id)
    total = count_items(db, owner_id=current_user.id)
    return PaginatedResponse(
        items=items,
        total=total,
        page=page,
        page_size=page_size,
    )


@router.post("/items", response_model=ItemResponse, status_code=status.HTTP_201_CREATED)
def create(payload: ItemCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_active_user)) -> ItemResponse:
    item = create_item(db, payload.title, payload.description, owner_id=current_user.id)
    return item


@router.get("/items/{item_id}", response_model=ItemResponse)
def read(item_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_active_user)) -> ItemResponse:
    item = get_item(db, item_id)
    if not item or item.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    return item


@router.put("/items/{item_id}", response_model=ItemResponse)
def update(item_id: int, payload: ItemUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_active_user)) -> ItemResponse:
    item = get_item(db, item_id)
    if not item or item.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    changes = payload.model_dump(exclude_unset=True)
    item = update_item(db, item, **changes)
    return item


@router.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(item_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_active_user)) -> None:
    item = get_item(db, item_id)
    if not item or item.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    delete_item(db, item)