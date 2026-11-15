from casino.games.slots.paylines import get_middle_payline, count_matches
from casino.games.slots.symbols import Symbol
import random

reels = [
    [
    Symbol.RAVEN,
    Symbol.CANDLE,
    Symbol.MOON,
    Symbol.RAVEN,
    Symbol.KEY,
    Symbol.CANDLE,
    Symbol.GRIMOIRE,
    Symbol.SKULL,
    Symbol.RAVEN,
    Symbol.WITCH,
    ],
    [
    Symbol.CANDLE,
    Symbol.GRIMOIRE,
    Symbol.MOON,
    Symbol.RAVEN,
    Symbol.KEY,
    Symbol.CANDLE,
    Symbol.GRIMOIRE,
    Symbol.SKULL,
    Symbol.RAVEN,
    Symbol.WITCH,
    ],
    [
    Symbol.SKULL,
    Symbol.CANDLE,
    Symbol.MOON,
    Symbol.RAVEN,
    Symbol.KEY,
    Symbol.CANDLE,
    Symbol.GRIMOIRE,
    Symbol.SKULL,
    Symbol.RAVEN,
    Symbol.WITCH,
    ],
    [
    Symbol.KEY,
    Symbol.CANDLE,
    Symbol.MOON,
    Symbol.RAVEN,
    Symbol.KEY,
    Symbol.CANDLE,
    Symbol.GRIMOIRE,
    Symbol.SKULL,
    Symbol.RAVEN,
    Symbol.WITCH,
    ],
    [
    Symbol.WITCH,
    Symbol.CANDLE,
    Symbol.MOON,
    Symbol.WITCH,
    Symbol.KEY,
    Symbol.CANDLE,
    Symbol.GRIMOIRE,
    Symbol.SKULL,
    Symbol.RAVEN,
    Symbol.WITCH,
    ],
]

def spin_reel(reel_strip):
    reel_length = len(reel_strip)
    stop_position = random.randrange(reel_length)

    visible_symbols = []

    for offset in range(3):
        position = (stop_position + offset) % reel_length
        visible_symbols.append(reel_strip[position])

    return visible_symbols

def spin_slots(reel_strips=None):

    if reel_strips is None:
        reel_strips = reels

    return [spin_reel(reel) for reel in reel_strips]

def display_slots(results):
    for row in range(3):
        for col in range(5):
            print(results[col][row].value, end=" ")
        print()

if __name__ == "__main__":
    result = spin_slots()
    display_slots(result)
    payline = get_middle_payline(result)
    print("Middle Payline:", [symbol.value for symbol in payline])
    match_count = count_matches(payline)
    print("Number of matches in middle payline:", match_count)