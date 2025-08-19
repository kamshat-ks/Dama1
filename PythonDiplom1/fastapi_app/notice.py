from fastapi import APIRouter, Depends, HTTPException, Form
from sqlalchemy.orm import Session
import models, database

# Создаем роутер для всех заметок
router = APIRouter(prefix="/notes", tags=["Notes"])

# Получение сесси дб
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 1. Получить все заметки
@router.get("/")
def list_notes():
    db: Session = database.SessionLocal()
    notes = db.query(models.Note).all()
    db.close()
    return notes

# 2. Создать заметку
@router.post("/")
def create_note(title: str = Form(...), content: str = Form(...), owner_id: int = Form(...)):
    db: Session = database.SessionLocal()
    note = models.Note(title=title, content=content, owner_id=owner_id)
    db.add(note)
    db.commit()
    db.refresh(note)
    db.close()
    return note

# 3. Получить заметку по ID
@router.get("/{note_id}")
def get_note(note_id: int):
    db: Session = database.SessionLocal()
    note = db.query(models.Note).filter(models.Note.id == note_id).first()
    db.close()
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    return note

# 4. Обновить заметку
@router.put("/{note_id}")
def update_note(note_id: int, title: str = Form(...), content: str = Form(...)):
    db: Session = database.SessionLocal()
    note = db.query(models.Note).filter(models.Note.id == note_id).first()
    if not note:
        db.close()
        raise HTTPException(status_code=404, detail="Note not found")
    note.title = title
    note.content = content
    db.commit()
    db.close()
    return note

# 5. Удалить заметку
@router.delete("/{note_id}")
def delete_note(note_id: int):
    db: Session = database.SessionLocal()
    note = db.query(models.Note).filter(models.Note.id == note_id).first()
    if not note:
        db.close()
        raise HTTPException(status_code=404, detail="Note not found")
    db.delete(note)
    db.commit()
    db.close()
    return {"msg": "Note deleted"}

# 6. Поиск заметок по названию
@router.get("/search/")
def search_notes(q: str):
    db: Session = database.SessionLocal()
    notes = db.query(models.Note).filter(models.Note.title.contains(q)).all()
    db.close()
    return notes

# 7. Сортировка по названию
@router.get("/sort/title")
def sort_by_title():
    db: Session = database.SessionLocal()
    notes = db.query(models.Note).order_by(models.Note.title).all()
    db.close()
    return notes

# 8. Сортировка по id
@router.get("/sort/id")
def sort_by_id():
    db: Session = database.SessionLocal()
    notes = db.query(models.Note).order_by(models.Note.id).all()
    db.close()
    return notes

# 9. Удалить все заметки
@router.delete("/")
def delete_all_notes():
    db: Session = database.SessionLocal()
    db.query(models.Note).delete()
    db.commit()
    db.close()
    return {"message": "All notes deleted"}

# 10. Подсчитать заметки
@router.get("/count")
def count_notes():
    db: Session = database.SessionLocal()
    count = db.query(models.Note).count()
    db.close()
    return {"count": count}

# 11. Проверка соединения
@router.get("/ping")
def ping():
    return {"message": "pong"}

# 12. Получить последние 5 заметок
@router.get("/latest")
def latest_notes():
    db: Session = database.SessionLocal()
    notes = db.query(models.Note).order_by(models.Note.id.desc()).limit(5).all()
    db.close()
    return notes