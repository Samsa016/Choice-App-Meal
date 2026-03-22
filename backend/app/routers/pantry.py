from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import PantryItem
from ..schemas import PantryItemCreate, PantryItemResponse

router = APIRouter(prefix="/api/pantry", tags=["pantry"])


@router.get("", response_model=list[PantryItemResponse])
def list_items(db: Session = Depends(get_db)):
    return db.query(PantryItem).order_by(PantryItem.created_at.desc()).all()


@router.post("", response_model=PantryItemResponse, status_code=201)
def create_item(payload: PantryItemCreate, db: Session = Depends(get_db)):
    item = PantryItem(name=payload.name, quantity=payload.quantity)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.delete("/{item_id}", status_code=204)
def delete_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(PantryItem).filter(PantryItem.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    db.delete(item)
    db.commit()
