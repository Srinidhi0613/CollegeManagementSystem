from fastapi import FastAPI

from fastapi.middleware.cors import CORSMiddleware

from app.database import engine
from app.database import Base

from app.routes.student import router as student_router

from app.models.student import Student

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(
    student_router,
    prefix="/students",
    tags=["Students"]
)


@app.get("/")
def home():

    return {
        "message": "Backend Running"
    }