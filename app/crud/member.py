from sqlalchemy.orm import Session
from app.models.Members import Member

def create_member(db: Session, 
                  Member_FirstName,
                  Member_LastName, 
                  Member_Email, 
                  Member_Contact=None, 
                  Member_FlatNo=None,
                  Member_Floor=None):
    db_member = Member(Member_FirstName= Member_FirstName,
                       Member_LastName = Member_LastName,
                         Member_Email =Member_Email, 
                         Member_Contact = Member_Contact,
                           Member_FlatNo=Member_FlatNo,
                           Member_Floor=Member_Floor)
    db.add(db_member)
    db.commit()
    db.refresh(db_member)
    return db_member