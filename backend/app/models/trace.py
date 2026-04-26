import uuid
from sqlalchemy import Text, TIMESTAMP, ForeignKey, Integer, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
from app.db.session import Base


class Trace(Base):
    __tablename__ = "traces"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    version_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("versions.id"), nullable=False)
    ab_variant_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), ForeignKey("ab_variants.id"), nullable=True)
    prompt_text: Mapped[str] = mapped_column(Text, nullable=False)
    response_text: Mapped[str] = mapped_column(Text, nullable=False)
    model: Mapped[str | None] = mapped_column(Text)
    latency_ms: Mapped[int | None] = mapped_column(Integer)
    input_tokens: Mapped[int | None] = mapped_column(Integer)
    output_tokens: Mapped[int | None] = mapped_column(Integer)
    created_at = mapped_column(TIMESTAMP(timezone=True), server_default=func.now())

    version: Mapped["Version"] = relationship("Version", back_populates="traces")
    ab_variant: Mapped["AbVariant | None"] = relationship("AbVariant", back_populates="traces")
    score: Mapped["Score | None"] = relationship("Score", back_populates="trace", uselist=False)
