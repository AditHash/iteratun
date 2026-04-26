import uuid
from sqlalchemy import Text, TIMESTAMP, ForeignKey, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID, ARRAY
from app.db.session import Base


class Prompt(Base):
    __tablename__ = "prompts"
    __table_args__ = (UniqueConstraint("project_id", "name"),)

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("projects.id", ondelete="CASCADE"), nullable=False)
    name: Mapped[str] = mapped_column(Text, nullable=False)
    description: Mapped[str | None] = mapped_column(Text)
    tags: Mapped[list[str]] = mapped_column(ARRAY(Text), default=list)
    created_at = mapped_column(TIMESTAMP(timezone=True), server_default=func.now())

    project: Mapped["Project"] = relationship("Project", back_populates="prompts")
    versions: Mapped[list["Version"]] = relationship("Version", back_populates="prompt", cascade="all, delete-orphan")
    ab_tests: Mapped[list["AbTest"]] = relationship("AbTest", back_populates="prompt", cascade="all, delete-orphan")
