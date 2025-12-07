from fastapi import FastAPI
from app.database import Base, engine
from app.routers import operators, leads, sources, contacts

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Mini-CRM Lead Distribution")

app.include_router(operators.router, prefix="/operators", tags=["operators"])
app.include_router(leads.router, prefix="/leads", tags=["leads"])
app.include_router(sources.router, prefix="/sources", tags=["sources"])
app.include_router(contacts.router, prefix="/contacts", tags=["contacts"])
