from sqlalchemy import Column, Table, Integer, String
from app.database import Base

class Member(Base):
    __tablename__ = "Member_Details"
    id = Column(Integer, primary_key=True, index=True)
    Member_FirstName = Column(String, nullable=False)
    Member_LastName = Column(String, nullable=False)
    Member_Email = Column(String, nullable=False, unique=True)
    Member_Contact = Column(Integer)
    Member_FlatNo = Column(Integer)
    Member_Floor = Column(Integer)
