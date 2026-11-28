from datetime import datetime, timedelta, timezone
from typing import Literal
from pydantic import BaseModel, Field, model_validator

# Default to querying 100km around SF for the last week
DEFAULT_LATITUDE = 37.7749
DEFAULT_LONGITUDE = -122.4194
DEFAULT_MAX_RADIUS_KM = 100.0

def default_endtime() -> datetime:
    return datetime.now(timezone.utc)

def default_starttime() -> datetime:
    return datetime.now(timezone.utc) - timedelta(days=7)

class UsgsEventQueryParams(BaseModel):
    format: Literal["csv", "geojson", "kml", "quakeml", "text", "xml"] = "geojson"

    starttime: datetime = Field(default_factory=default_starttime)
    endtime: datetime = Field(default_factory=default_endtime)
    updatedafter: datetime | None = None

    latitude: float | None = Field(default=DEFAULT_LATITUDE, ge=-90, le=90)
    longitude: float | None = Field(default=DEFAULT_LONGITUDE, ge=-180, le=180)
    maxradiuskm: float | None = Field(default=DEFAULT_MAX_RADIUS_KM, ge=0, le=20001.6)
    maxradius: float | None = Field(default=None, ge=0, le=180)

    @model_validator(mode="before")
    @classmethod
    def handle_mutually_exclusive_defaults(cls, data: object) -> object:
        # If a caller passes maxradius (degrees), clear the default maxradiuskm
        # so the validator doesn't fail on mutual exclusivity.
        if isinstance(data, dict) and "maxradius" in data and "maxradiuskm" not in data:
            data["maxradiuskm"] = None
        return data

    @model_validator(mode="after")
    def validate_usgs_rules(self) -> "UsgsEventQueryParams":
        if self.maxradius is not None and self.maxradiuskm is not None:
            raise ValueError("maxradius and maxradiuskm are mutually exclusive.")
        return self