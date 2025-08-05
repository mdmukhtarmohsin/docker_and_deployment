from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from . import models, schemas, database

router = APIRouter()

@router.post("/menu/", response_model=schemas.MenuItem)
def create_menu_item(menu_item: schemas.MenuItemCreate, db: Session = Depends(database.get_db)):
    db_menu_item = models.MenuItem(**menu_item.dict())
    db.add(db_menu_item)
    db.commit()
    db.refresh(db_menu_item)
    return db_menu_item

@router.get("/menu/", response_model=list[schemas.MenuItem])
def read_menu_items(skip: int = 0, limit: int = 10, db: Session = Depends(database.get_db)):
    menu_items = db.query(models.MenuItem).offset(skip).limit(limit).all()
    return menu_items

@router.get("/menu/{menu_item_id}", response_model=schemas.MenuItem)
def read_menu_item(menu_item_id: int, db: Session = Depends(database.get_db)):
    menu_item = db.query(models.MenuItem).filter(models.MenuItem.id == menu_item_id).first()
    if menu_item is None:
        raise HTTPException(status_code=404, detail="Menu item not found")
    return menu_item

@router.put("/menu/{menu_item_id}", response_model=schemas.MenuItem)
def update_menu_item(menu_item_id: int, menu_item: schemas.MenuItemUpdate, db: Session = Depends(database.get_db)):
    db_menu_item = db.query(models.MenuItem).filter(models.MenuItem.id == menu_item_id).first()
    if db_menu_item is None:
        raise HTTPException(status_code=404, detail="Menu item not found")
    for key, value in menu_item.dict(exclude_unset=True).items():
        setattr(db_menu_item, key, value)
    db.commit()
    db.refresh(db_menu_item)
    return db_menu_item

@router.delete("/menu/{menu_item_id}", response_model=schemas.MenuItem)
def delete_menu_item(menu_item_id: int, db: Session = Depends(database.get_db)):
    db_menu_item = db.query(models.MenuItem).filter(models.MenuItem.id == menu_item_id).first()
    if db_menu_item is None:
        raise HTTPException(status_code=404, detail="Menu item not found")
    db.delete(db_menu_item)
    db.commit()
    return db_menu_item