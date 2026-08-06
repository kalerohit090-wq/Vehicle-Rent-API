from fastapi import FastAPI

from database import Base, engine
# import models
from vehicle import router

# Create database tables
Base.metadata.create_all(bind=engine)

# Create FastAPI app
app = FastAPI(title="Vehicle Rental API")

# Include router
app.include_router(router)