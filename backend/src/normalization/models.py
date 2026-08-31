"""Unified VGIAnalyzer domain models.

Every ingestion adapter normalizes its raw external payload into these pydantic
v2 models before anything touches storage. The schema is source-agnostic: all
source-specific identifiers are kept as free-form ``external_ids`` so that any
source (IGDB, RAWG, MobyGames, Wikidata, Steam, OpenCritic, ...) can be mapped
onto it without changing the contract.
"""

import datetime
from enum import Enum
from typing import Any

from pydantic import BaseModel, ConfigDict, Field

__all__ = [
    "Game",
    "Company",
    "Platform",
    "Genre",
    "Rating",
    "SeriesPoint",
    "ScoreType",
]


class _StrictModel(BaseModel):
    """Base for all unified models: strict and reject unknown fields."""

    model_config = ConfigDict(strict=True, extra="forbid")


class Genre(_StrictModel):
    id: int
    name: str


class Platform(_StrictModel):
    id: int
    name: str
    manufacturer: str | None = None
    generation: int | None = None
    release_date: datetime.date | None = None


class Company(_StrictModel):
    id: int
    name: str
    country: str | None = None
    employees: int | None = None
    founded: datetime.date | None = None
    parent_id: int | None = None
    website: str | None = None
    awards: list[str] = Field(default_factory=list)
    external_ids: dict[str, Any] = Field(default_factory=dict)


class Game(_StrictModel):
    id: int
    name: str
    release_date: datetime.date | None = None
    summary: str | None = None
    genres: list[Genre] = Field(default_factory=list)
    platforms: list[Platform] = Field(default_factory=list)
    developers: list[Company] = Field(default_factory=list)
    publishers: list[Company] = Field(default_factory=list)
    modes: list[str] = Field(default_factory=list)
    themes: list[str] = Field(default_factory=list)
    tags: list[str] = Field(default_factory=list)
    metacritic_score: int | None = None
    external_ids: dict[str, Any] = Field(default_factory=dict)


class ScoreType(str, Enum):
    CRITIC = "critic"
    USER = "user"
    AGGREGATE = "aggregate"


class Rating(_StrictModel):
    id: int
    game_id: int
    source: str
    score: float
    score_type: ScoreType
    recommendation_pct: float | None = None
    played_hours: float | None = None
    date: datetime.date | None = None


class SeriesPoint(_StrictModel):
    id: int
    game_id: int
    metric: str
    value: float
    date: datetime.date

