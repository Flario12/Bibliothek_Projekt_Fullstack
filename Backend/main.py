from fastapi import FastAPI
from routers import (books_router, loans_router)
from database import engine
import models
# Erstellt alle Tabellen in der Datenbank beim Start (falls nicht existent)
models.Base.metadata.create_all(bind=engine)
# Haupt-API-Instanz erzeugen
app = FastAPI(
 title="Meine Class-Based FastAPI",
 description="Ein Projekt mit modularen CBVs, SQLite und Vererbung.",
 version="1.0.0"
)

# Ausgelagerte Router mit der Hauptanwendung verknüpfen
app.include_router(books_router.router)
app.include_router(loans_router.router)

@app.get("/")
def root():
 return {"message": "Willkommen bei der API! Besuche /docs für die SwaggerUI."}

# uvicorn main:app --reload