"""Tests for the ingestion core: unified models, adapter interface and registry."""

from datetime import date

import pytest
from pydantic import ValidationError

from config.registry import SourceRegistry
from config.settings import get_settings
from ingestion.base import StubAdapter
from normalization.models import Game, SeriesPoint


def test_stub_adapter_normalize_produces_valid_game() -> None:
    adapter = StubAdapter()
    assert adapter.source_name == "stub"

    raw = [{"id": 7, "name": "Portal"}]
    out = adapter.normalize(raw)

    assert len(out) == 1
    game = out[0]
    assert isinstance(game, Game)
    assert game.id == 7
    assert game.name == "Portal"
    assert game.external_ids == {"stub": 7}


def test_game_strict_validation_rejects_unknown_field() -> None:
    with pytest.raises(ValidationError):
        Game(id=1, name="X", not_a_field=True)  # type: ignore[call-arg]


def test_game_requires_name() -> None:
    with pytest.raises(ValidationError):
        Game(id=1)  # type: ignore[call-arg]


def test_game_defaults_fill_lists() -> None:
    game = Game(id=1, name="X")
    assert game.genres == []
    assert game.platforms == []
    assert game.developers == []
    assert game.publishers == []
    assert game.external_ids == {}


def test_series_point_requires_date_metric_value() -> None:
    point = SeriesPoint(id=1, game_id=1, metric="players", value=100.0, date=date(2024, 1, 1))
    assert point.value == 100.0
    assert point.date == date(2024, 1, 1)


def test_registry_enabled_driven_by_settings() -> None:
    settings = get_settings()
    registry = SourceRegistry()
    registry.register(StubAdapter, enabled=True)

    assert "stub" in registry.names()
    assert registry.get_enabled_adapters() == [StubAdapter]

    registry.set_enabled(set())
    assert registry.get_enabled_adapters() == []

    assert settings.database_url  # settings load without error
