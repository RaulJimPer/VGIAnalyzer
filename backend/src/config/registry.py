"""Source registry.

Lists every known data source with an enabled/disabled state and exposes the
active adapters. Driven by settings/env (``SOURCES_ENABLED``), never by code
special-casing a source. No API keys live here (see AGENTS.md).
"""

from dataclasses import dataclass
from typing import TYPE_CHECKING

from config.settings import get_settings

if TYPE_CHECKING:
    from ingestion.base import BaseAdapter

__all__ = ["SourceEntry", "SourceRegistry", "get_registry"]


@dataclass(frozen=True)
class SourceEntry:
    """A registered source: display name, enabled flag and adapter class."""

    name: str
    enabled: bool
    adapter_class: type["BaseAdapter"]


class SourceRegistry:
    """In-memory registry of available sources.

    Adapters register themselves via :meth:`register` (usually at import time
    of their adapter module). :meth:`set_enabled` toggles state from env. The
    registry itself never special-cases a concrete source.
    """

    def __init__(self) -> None:
        self._entries: dict[str, SourceEntry] = {}

    def register(
        self, adapter_class: type["BaseAdapter"], enabled: bool = False
    ) -> None:
        """Register an adapter under its ``source_name``."""
        name = adapter_class.source_name
        self._entries[name] = SourceEntry(
            name=name, enabled=enabled, adapter_class=adapter_class
        )

    def set_enabled(self, names: set[str]) -> None:
        """Enable exactly the sources in ``names``, disabling the rest."""
        self._entries = {
            name: SourceEntry(
                name=entry.name,
                enabled=name in names,
                adapter_class=entry.adapter_class,
            )
            for name, entry in self._entries.items()
        }

    def names(self) -> set[str]:
        """All registered source names."""
        return set(self._entries)

    def get_enabled_adapters(self) -> list[type["BaseAdapter"]]:
        """Return the adapter classes of every enabled source."""
        return [
            entry.adapter_class
            for entry in self._entries.values()
            if entry.enabled
        ]


_registry: SourceRegistry | None = None


def get_registry() -> SourceRegistry:
    """Return the process-wide source registry, built once from settings.

    Any source listed in ``SOURCES_ENABLED`` (env) is enabled; all others stay
    disabled.
    """
    global _registry
    if _registry is None:
        settings = get_settings()
        _registry = SourceRegistry()
        _registry.set_enabled(set(settings.sources_enabled))
    return _registry
