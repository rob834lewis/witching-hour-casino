
from casino.games.slots.reels import display_slots, spin_slots
from casino.games.slots.payouts import calculate_total_payout
from casino.games.slots.paylines import PAYLINES

def play_spin(bet_per_line, reel_strips=None):
    results = spin_slots(reel_strips)
    payout = calculate_total_payout(results, bet_per_line)

    return results, payout

if __name__ == "__main__":
    
    balance = 1000
    
    while balance > 0:
        user_input = input(f"Your balance is {balance} credits. Enter your wager (or 'q' to quit): ")
        
        if user_input.lower().strip() == 'q':
            print("Thank you for playing!")
            break
        
        try:
            wager = int(user_input)
            total_bet = wager * len(PAYLINES)
            
            if wager <= 0:
                print("Wager must be a positive number.")
                continue
            elif balance < total_bet:
                print("Insufficient balance to place the wager.")
                continue

            results, payout = play_spin(wager)
            
            print("""
        ========================================
                THE WITCHING HOUR
        ========================================
        """)


            display_slots(results)

            balance += payout - total_bet

            print(f"""
        BET: {total_bet} credits
        WIN: {payout} credits
        BALANCE: {balance} credits
        """)

        except ValueError:
            print("Invalid input. Please enter a valid number or 'q' to quit.")

    else:
        print("Insufficient balance to continue playing. Game over!")
    