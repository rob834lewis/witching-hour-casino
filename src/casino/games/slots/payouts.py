from casino.games.slots.symbols import Symbol
from casino.games.slots.paylines import PAYLINES, count_matches, get_payline

PAYTABLE = {
    Symbol.RAVEN: {
        3: 2,
        4: 5,
        5: 10,
    },
    Symbol.CANDLE: {
        3: 2,
        4: 5,
        5: 10,
    },
    Symbol.MOON: {
        3: 3,
        4: 8,
        5: 20,
    },
    Symbol.KEY: {
        3: 3,
        4: 8,
        5: 20,
    },
    Symbol.GRIMOIRE: {
        3: 5,
        4: 15,
        5: 40,
    },
    Symbol.SKULL: {
        3: 5,
        4: 15,
        5: 40,
    },
    Symbol.CRYSTAL: {
        3: 10,
        4: 25,
        5: 75,
    },
    Symbol.WITCH: {
        3: 15,
        4: 50,
        5: 150,
    },
}

def calculate_payout(payline, bet):
    matches = count_matches(payline)
    if matches < 3:
        return 0

    symbol = payline[0]
    payout_multiplier = PAYTABLE.get(symbol, {}).get(matches, 0)
    return bet * payout_multiplier

def calculate_total_payout(results, bet_per_line, paylines=None):
    total_payout = 0

    if paylines is None:
        paylines = PAYLINES

    for pattern in paylines:
        payline = get_payline(results, pattern)
        total_payout += calculate_payout(payline, bet_per_line)

    return total_payout