from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.crud.member import create_member
from app.database import get_db
from app import crud

router = APIRouter(prefix="/members", tags=["members"])



@router.post("/")
#@router.post("/add-member")
def add_member(
    Member_Firstname: str,
    Member_LastName: str,
    Member_Email: str,
    Member_Contact: str,
    Member_FlatNo: str,
    Member_Floor: str,
    db: Session = Depends(get_db)

):

 return create_member(db, Member_Firstname,Member_LastName,Member_Email, Member_Contact, Member_FlatNo,Member_Floor)