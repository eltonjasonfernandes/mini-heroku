from sqlalchemy import Column, Integer, String
from api.database import Base

class AppModel(Base):
    __tablename__ = "apps"

    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True)
    repo_url = Column(String)
