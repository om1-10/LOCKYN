
from sqlalchemy import (
    CheckConstraint,
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
    func,
)
from sqlalchemy.orm import relationship

from app.database import Base


DOCUMENT_STATUSES = ("uploaded", "processing", "ready")


class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)

    filename = Column(String(255), nullable=False)

    file_path = Column(String(500), nullable=False)

    uploaded_by_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    # Department that owns this document
    department_id = Column(
        Integer,
        ForeignKey("departments.id"),
        nullable=True
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    status = Column(
        String(30),
        nullable=False,
        server_default="uploaded"
    )

    __table_args__ = (
        CheckConstraint(
            "status IN ('uploaded', 'processing', 'ready')",
            name="ck_documents_status",
        ),
    )

    uploaded_by = relationship("User")
