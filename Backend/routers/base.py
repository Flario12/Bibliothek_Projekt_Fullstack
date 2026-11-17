from fastapi import HTTPException
from sqlalchemy.orm import Session
# Basisklasse: Dient als Vorlage für unsere Router-Klassen
class BaseAPI:
 def get_or_404(self, db: Session, model, item_id: int):
    # Sucht in der Datenbank nach einem Datensatz mit der übergebenen ID
    item = db.query(model).filter(model.id == item_id).first()
    # Wird nichts gefunden → sauberer HTTP 404 Fehler statt Programmabsturz
    if not item:
        raise HTTPException(
        status_code=404,
        detail=f"Eintrag in '{model.__tablename__}' mit ID {item_id} nicht gefunden"
    )
    return item

