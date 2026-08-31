"""Common adapter interface for VGIAnalyzer data sources.

Every source (IGDB, RAWG, MobyGames, Wikidata, Steam, ...) is implemented as an
adapter subclassing :class:`BaseAdapter`. The core pipeline never special-cases
a concrete source; it only talks to this interface.

Adapters:

- expose ``source_name``,
- ``fetch()`` returns raw payloads (async, owns its HTTP client),
- ``normalize()`` maps those raw payloads into the unified pydantic models.

:class:`StubAdapter` is a no-network example used by tests and as a template.
"""

from abc import ABC, abstractmethod
from typing import Any, cast

import httpx

from normalization.models import (
    Company,
    Game,
    Genre,
    Platform,
    Rating,
    SeriesPoint,
)

__all__ = ["BaseAdapter", "StubAdapter", "UnifiedModel", "RawRecord"]

UnifiedModel = Game | Company | Platform | Genre | Rating | SeriesPoint

# A single raw record from an external source. Value types are unknown until
# validated by the unified pydantic models.
RawRecord = dict[str, Any]


class BaseAdapter(ABC):
    """Contract every source adapter must implement."""

    source_name: str

    @abstractmethod
    async def fetch(self, client: httpx.AsyncClient, **params: str) -> list[RawRecord]:
        """Return raw payloads from the external source.

        The adapter owns its request logic (endpoint, auth, pagination, rate
        limiting). Network failures should be raised/handled here.
        """
        raise NotImplementedError

    @abstractmethod
    def normalize(self, raw: list[RawRecord]) -> list[UnifiedModel]:
        """Map raw payloads into the unified pydantic models."""
        raise NotImplementedError


class StubAdapter(BaseAdapter):
    """No-network example adapter used by tests.

    Demonstrates the interface and validates a normalize() that produces a
    valid unified Game model. Does not perform any network call.
    """

    source_name = "stub"

    async def fetch(self, client: httpx.AsyncClient, **params: str) -> list[RawRecord]:
        return [{"name": params.get("name", "Stub Game"), "id": 1}]

    def normalize(self, raw: list[RawRecord]) -> list[UnifiedModel]:
        games: list[UnifiedModel] = []
        for item in raw:
            games.append(
                Game(
                    id=cast(int, item["id"]),
                    name=cast(str, item["name"]),
                    external_ids={"stub": item["id"]},
                )
            )
        return games
