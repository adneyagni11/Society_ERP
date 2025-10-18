from fastapi import FastAPI
from app.routers import member  # import other routers later: billing, admin, notice

app = FastAPI(title="Society Management API")


app.include_router(member.router)