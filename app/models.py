from sqlalchemy import  String, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base
from datetime import datetime


class URL(Base):
    __tablename__ = "urls"
    
    id: Mapped[int] = mapped_column(primary_key=True,
                                    index=True)
    long_url: Mapped[str] = mapped_column(String)
    short_code: Mapped[str] = mapped_column(String(20),
                                            unique=True,
                                            index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True),
                                                 server_default=func.now())