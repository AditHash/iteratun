import uuid
from sqlalchemy import ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
from app.db.session import Base


class AbVariant(Base):
    __tablename__ = "ab_variants"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    ab_test_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("ab_tests.id", ondelete="CASCADE"), nullable=False)
    version_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("versions.id"), nullable=False)
    split_pct: Mapped[int] = mapped_column(Integer, nullable=False)
    call_count: Mapped[int] = mapped_column(Integer, default=0)

    ab_test: Mapped["AbTest"] = relationship("AbTest", back_populates="variants")
    version: Mapped["Version"] = relationship("Version", back_populates="ab_variants")
    traces: Mapped[list["Trace"]] = relationship("Trace", back_populates="ab_variant")
