"""SQLAlchemy declarative base and common model utilities."""

from datetime import datetime, timezone
from typing import Annotated

from sqlalchemy import DateTime, TypeDecorator
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    """Base class for all SQLAlchemy models."""

    pass


class UtcDateTimeType(TypeDecorator):
    """Type decorator for timezone-aware UTC datetimes."""

    impl = DateTime(timezone=True)
    cache_ok = True

    def process_bind_param(self, value: datetime | None, dialect) -> datetime | None:
        """Convert to UTC before storing."""
        if value is not None:
            if value.tzinfo is None:
                # Assume naive datetimes are UTC
                value = value.replace(tzinfo=timezone.utc)
            else:
                # Convert to UTC
                value = value.astimezone(timezone.utc)
        return value

    def process_result_value(self, value: datetime | None, dialect) -> datetime | None:
        """Ensure returned value is timezone-aware UTC."""
        if value is not None:
            if value.tzinfo is None:
                value = value.replace(tzinfo=timezone.utc)
            else:
                value = value.astimezone(timezone.utc)
        return value


def utc_now_callable() -> datetime:
    """Return current UTC datetime with timezone info."""
    return datetime.now(timezone.utc)


# Type annotation for UTC timestamps
UtcDateTime = Annotated[
    datetime,
    mapped_column(
        UtcDateTimeType(),
        default=utc_now_callable,
        nullable=False,
    ),
]

UtcDateTimeUpdated = Annotated[
    datetime,
    mapped_column(
        UtcDateTimeType(),
        default=utc_now_callable,
        onupdate=utc_now_callable,
        nullable=False,
    ),
]