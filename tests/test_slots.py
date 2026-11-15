from casino.games.slots.symbols import Symbol
from casino.games.slots.paylines import count_matches
from casino.games.slots.payouts import calculate_payout
from casino.games.slots.payouts import calculate_total_payout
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

def test_multiple_payline_payout():
    results = [
        [Symbol.RAVEN, Symbol.MOON, Symbol.SKULL],
        [Symbol.RAVEN, Symbol.MOON, Symbol.SKULL],
        [Symbol.RAVEN, Symbol.MOON, Symbol.SKULL],
        [Symbol.KEY, Symbol.WITCH, Symbol.CANDLE],
        [Symbol.KEY, Symbol.WITCH, Symbol.CANDLE],
    ]
    test_paylines = [
        (1, 1, 1, 1, 1),
        (0, 0, 0, 0, 0),
        (2, 2, 2, 2, 2),
        (0, 1, 2, 1, 0),
        (2, 1, 0, 1, 2),
    ]
    assert calculate_total_payout(results, 1, test_paylines) == 10  # 5 from the first payline and 5 from the second payline
    assert calculate_total_payout(results, 1) == 17

    