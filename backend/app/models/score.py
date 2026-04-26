import uuid
from sqlalchemy import Text, TIMESTAMP, ForeignKey, Float, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
from app.db.session import Base


class Score(Base):
    __tablename__ = "scores"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    trace_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("traces.id", ondelete="CASCADE"), unique=True, nullable=False)
    version_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("versions.id"), nullable=False)
    relevance: Mapped[float | None] = mapped_column(Float)
    instruction_following: Mapped[float | None] = mapped_column(Float)
    tone_consistency: Mapped[float | None] = mapped_column(Float)
    length_appropriateness: Mapped[float | None] = mapped_column(Float)
    overall: Mapped[float | None] = mapped_column(Float)
    raw_judge_output: Mapped[str | None] = mapped_column(Text)
    created_at = mapped_column(TIMESTAMP(timezone=True), server_default=func.now())

    trace: Mapped["Trace"] = relationship("Trace", back_populates="score")
    version: Mapped["Version"] = relationship("Version", back_populates="scores")
