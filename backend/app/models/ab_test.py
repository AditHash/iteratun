import uuid
from sqlalchemy import Text, TIMESTAMP, ForeignKey, Integer, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
from app.db.session import Base


class AbTest(Base):
    __tablename__ = "ab_tests"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    prompt_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("prompts.id", ondelete="CASCADE"), nullable=False)
    name: Mapped[str] = mapped_column(Text, nullable=False)
    status: Mapped[str] = mapped_column(Text, default="running")
    winner_version: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), ForeignKey("versions.id"))
    min_samples: Mapped[int] = mapped_column(Integer, default=100)
    created_at = mapped_column(TIMESTAMP(timezone=True), server_default=func.now())
    ended_at = mapped_column(TIMESTAMP(timezone=True), nullable=True)

    prompt: Mapped["Prompt"] = relationship("Prompt", back_populates="ab_tests")
    variants: Mapped[list["AbVariant"]] = relationship("AbVariant", back_populates="ab_test", cascade="all, delete-orphan")
