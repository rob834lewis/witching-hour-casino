from casino.games.slots.symbols import Symbol
from casino.games.slots.paylines import count_matches
from casino.games.slots.payouts import calculate_payout
import pytest

@pytest.mark.parametrize(
    "payline, expected",
    [
        ([Symbol.RAVEN] * 5, 5),
        ([Symbol.RAVEN, Symbol.RAVEN, Symbol.CANDLE], 2),
        ([Symbol.RAVEN, Symbol.CANDLE], 1),
        ([Symbol.RAVEN, Symbol.CANDLE, Symbol.RAVEN, Symbol.RAVEN, Symbol.RAVEN], 1),
        ([], 0),
    ],
)
def test_count_matches(payline, expected):
    assert count_matches(payline) == expected

@pytest.mark.parametrize(
    "payline, bet, expected",
    [
        ([Symbol.RAVEN, Symbol.RAVEN, Symbol.RAVEN, Symbol.CANDLE, Symbol.WITCH], 5, 10),
        ([Symbol.MOON, Symbol.MOON, Symbol.MOON, Symbol.MOON, Symbol.CANDLE], 2, 16),
        ([Symbol.WITCH, Symbol.WITCH, Symbol.WITCH, Symbol.WITCH, Symbol.WITCH], 1, 150),
        ([Symbol.SKULL, Symbol.SKULL, Symbol.MOON, Symbol.WITCH, Symbol.CANDLE], 10, 0),
        ([Symbol.SKULL, Symbol.WITCH, Symbol.MOON, Symbol.RAVEN, Symbol.CANDLE], 5, 0),
        ([], 5, 0),
    ],
)
def test_calculate_payout(payline, bet, expected):
    assert calculate_payout(payline, bet) == expected