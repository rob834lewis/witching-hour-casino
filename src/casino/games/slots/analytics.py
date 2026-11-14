
from casino.games.slots.paylines import count_matches
from casino.games.slots.reels import reels
from casino.games.slots.engine import play_spin
from casino.games.slots.payouts import calculate_payout

from itertools import product

def simulate_spins(number_of_spins, bet=1):

    total_wagered = 0
    total_paid = 0
    winning_spins = 0

    for spin in range(number_of_spins):
        _, payout = play_spin(bet)
        total_wagered += bet
        total_paid += payout
        if payout > 0:
            winning_spins += 1
    return winning_spins, (total_paid /total_wagered) * 100  # Return the payout percentage

def calculate_theoretical_rtp():
    combination_count = 0
    total_paid = 0
    winning_combinations = 0
    winning_symbols = {}
    winning_matches = {}
    symbol_payouts = {}

    ranges = [range(len(reel)) for reel in reels]

    for stops in product(*ranges):

        combination_count += 1

        payline = [
            reels[0][(stops[0] + 1) % len(reels[0])],
            reels[1][(stops[1] + 1) % len(reels[1])],
            reels[2][(stops[2] + 1) % len(reels[2])],
            reels[3][(stops[3] + 1) % len(reels[3])],
            reels[4][(stops[4] + 1) % len(reels[4])],
        ]

        bet = 1  # Assuming a bet of 1 credit for theoretical calculations
        payout = calculate_payout(payline, bet)
        symbol = payline[0]
        if payout > 0:
            winning_combinations += 1
            winning_symbols[symbol] = winning_symbols.get(symbol, 0) + 1
            matches = count_matches(payline)
            winning_matches[matches] = winning_matches.get(matches, 0) + 1
            symbol_payouts[symbol] = symbol_payouts.get(symbol, 0) + payout

        total_paid += payout

    rtp = (total_paid / combination_count) * 100
    hit_frequency = (winning_combinations / combination_count) * 100

    return rtp, hit_frequency, winning_symbols, winning_matches, symbol_payouts


theoretical_rtp, theoretical_hit_frequency, winning_symbols, winning_matches, symbol_payouts = calculate_theoretical_rtp()
print(f"Theoretical RTP: {theoretical_rtp:.2f}%")
print(f"Theoretical Hit Frequency: {theoretical_hit_frequency:.2f}%")
print(f"Winning Symbols: {winning_symbols}")
print(f"Winning Matches: {winning_matches}")
print(f"Symbol Payouts: {symbol_payouts}")

if __name__ == "__main__":
    winning_spins, rtp = simulate_spins(100_000)
    print(f"Observed RTP: {rtp:.2f}%, based on 100,000 spins with {winning_spins} winning spins.")