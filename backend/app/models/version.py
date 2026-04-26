import uuid
from sqlalchemy import Text, TIMESTAMP, ForeignKey, Integer, Boolean, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
from app.db.session import Base


class Version(Base):
    __tablename__ = "versions"
    __table_args__ = (UniqueConstraint("prompt_id", "version_num"),)

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    prompt_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("prompts.id", ondelete="CASCADE"), nullable=False)
    version_num: Mapped[int] = mapped_column(Integer, nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    changelog: Mapped[str | None] = mapped_column(Text)
    is_active: Mapped[bool] = mapped_column(Boolean, default=False)
    created_by: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id"))
    created_at = mapped_column(TIMESTAMP(timezone=True), server_default=func.now())

    prompt: Mapped["Prompt"] = relationship("Prompt", back_populates="versions")
    traces: Mapped[list["Trace"]] = relationship("Trace", back_populates="version")
    scores: Mapped[list["Score"]] = relationship("Score", back_populates="version")
    ab_variants: Mapped[list["AbVariant"]] = relationship("AbVariant", back_populates="version")
