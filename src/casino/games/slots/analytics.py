
from collections import Counter

from casino.games.slots.reels import reels
from casino.games.slots.engine import play_spin
from casino.games.slots.payouts import calculate_total_payout, calculate_payout
from casino.games.slots.paylines import PAYLINES, get_payline, count_matches

from itertools import product
from math import prod

def count_reel_combinations():
    return prod(len(reel) for reel in reels)

def simulate_spins(number_of_spins, bet=1, reel_strips=None):

    total_wagered = 0
    total_paid = 0
    winning_spins = 0
    profitable_spins = 0
    symbol_statistics = {}
    match_statistics = {}
    symbol_match_statistics = {}

    cost_per_spin = bet * len(PAYLINES)
    for spin in range(number_of_spins):
        results, payout = play_spin(bet, reel_strips)
        total_wagered += cost_per_spin
        total_paid += payout
        if payout > 0:
            winning_spins += 1
            if payout > cost_per_spin:
                profitable_spins += 1

        for pattern in PAYLINES:

            payline = get_payline(results, pattern)

            line_payout = calculate_payout(payline, bet)

            if line_payout > 0:

                symbol = payline[0]
                matches = count_matches(payline)

                if symbol not in symbol_match_statistics:
                    symbol_match_statistics[symbol] = {}

                symbol_match_statistics[symbol][matches] = (
                    symbol_match_statistics[symbol].get(matches, 0) + 1
                )

                if symbol not in symbol_statistics:
                    symbol_statistics[symbol] = {
                        "wins": 0,
                        "payout": 0
                    }

                symbol_statistics[symbol]["wins"] += 1
                symbol_statistics[symbol]["payout"] += line_payout
                match_statistics[matches] = match_statistics.get(matches, 0) + 1
                                
    return (
        winning_spins,
        profitable_spins,
        (total_paid / total_wagered) * 100,
        symbol_statistics,
        match_statistics,
        symbol_match_statistics
    )

def calculate_theoretical_rtp():

    # Initialise our counters
    combination_count = 0
    total_paid = 0
    winning_combinations = 0

    # We're betting 1 credit on each payline
    bet_per_line = 1

    # Generate a range of possible stopping positions for each reel
    ranges = [range(len(reel)) for reel in reels]

    # Iterate through every possible combination of reel stops
    for stops in product(*ranges):

        results = []

        # Reconstruct the visible symbols for each reel
        for reel, stop in zip(reels, stops):

            visible_symbols = [
                reel[(stop + offset) % len(reel)]
                for offset in range(3)
            ]

            results.append(visible_symbols)

        # Calculate the payout across all 20 paylines
        payout = calculate_total_payout(results, bet_per_line)

        # Update our counters
        combination_count += 1
        total_paid += payout

        if payout > 0:
            winning_combinations += 1

    # Calculate the total amount wagered
    total_wagered = combination_count * bet_per_line * len(PAYLINES)

    # Calculate theoretical RTP
    rtp = (total_paid / total_wagered) * 100

    # Calculate the percentage of spins producing at least one win
    hit_frequency = (winning_combinations / combination_count) * 100

    return rtp, hit_frequency

def analyse_reel_symbols():

    for reel_number, reel in enumerate(reels, start=1):

        symbol_counts = Counter(reel)

        print(f"\nReel {reel_number}")

        for symbol, count in symbol_counts.items():
            print(f"{symbol.name}: {count}")

def estimate_rtp(
    symbol_match_statistics,
    paytable,
    number_of_spins,
    bet_per_line=1
):
    total_paid = 0

    for symbol, matches in symbol_match_statistics.items():

        for match_count, frequency in matches.items():

            multiplier = paytable[symbol][match_count]

            total_paid += frequency * multiplier * bet_per_line

    total_wagered = number_of_spins * bet_per_line * len(PAYLINES)

    return (total_paid / total_wagered) * 100


def calculate_symbol_rtp(
    symbol_match_statistics,
    paytable,
    number_of_spins,
    bet_per_line=1
):
    total_wagered = number_of_spins * bet_per_line * len(PAYLINES)

    symbol_rtp = {}

    for symbol, matches in symbol_match_statistics.items():

        total_paid = 0

        for match_count, frequency in matches.items():

            multiplier = paytable[symbol][match_count]

            total_paid += frequency * multiplier * bet_per_line

        symbol_rtp[symbol] = (total_paid / total_wagered) * 100

    return symbol_rtp

if __name__ == "__main__":

    rtp, hit_frequency = calculate_theoretical_rtp()

    print(f"Theoretical RTP: {rtp:.2f}%")
    print(f"Hit frequency: {hit_frequency:.2f}%")

    analyse_reel_symbols()
    print(f"Total possible reel combinations: {count_reel_combinations()}")

    winning_spins, profitable_spins, rtp, symbol_statistics, match_statistics, symbol_match_statistics = simulate_spins(100_000)
    print(f"Observed RTP: {rtp:.2f}%, based on 100,000 spins with {winning_spins} winning spins and {profitable_spins} profitable spins.")