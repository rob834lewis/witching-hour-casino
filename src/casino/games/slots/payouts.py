from casino.games.slots.symbols import Symbol
from casino.games.slots.paylines import count_matches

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