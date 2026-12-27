"""Tests for the custom SYMBOL_WORDS replacement list."""
from __future__ import annotations

import pytest
from slugify import PRE_TRANSLATIONS, SYMBOL_WORDS, slugify


@pytest.mark.parametrize(('text', 'expected'), [
    ('Black & White Case', 'black-and-white-case'),
    ('50% Off', '50-percent-off'),
    ('Galaxy S26+ Case', 'galaxy-s26-plus-case'),
    ('Case for 19€', 'case-for-19-euro'),
    ('Clear Case', 'clear-case'),
])
def test_symbols_become_words(text: str, expected: str) -> None:
    assert slugify(text, replacements=SYMBOL_WORDS, replacement_stage='pre') == expected


def test_default_behaviour_is_unchanged() -> None:
    assert slugify('50% Off & More') == '50-off-more'


def test_symbols_are_not_added_to_pre_translations() -> None:
    assert not set(SYMBOL_WORDS) & set(PRE_TRANSLATIONS)
