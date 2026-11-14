
from casino.games.slots.reels import display_slots, spin_slots
from casino.games.slots.paylines import get_middle_payline
from casino.games.slots.payouts import calculate_payout

def play_spin(bet):
    results = spin_slots()
    payline = get_middle_payline(results)
    payout = calculate_payout(payline, bet)
    
    return results, payout

if __name__ == "__main__":
    
    balance = 100
    
    while balance > 0:
        user_input = input(f"Your balance is {balance} credits. Enter your wager (or 'q' to quit): ")
        
        if user_input.lower().strip() == 'q':
            print("Thank you for playing!")
            break
        
        try:
            wager = int(user_input)
            if wager <= 0:
                print("Wager must be a positive number.")
                continue
            elif balance < wager:
                print("Insufficient balance to place the wager.")
                continue

            results, payout = play_spin(wager)
            
            print("""
        ========================================
                THE WITCHING HOUR
        ========================================
        """)


            display_slots(results)

            balance += payout - wager

            print(f"""
        BET: {wager} credits
        WIN: {payout} credits
        BALANCE: {balance} credits
        """)

        except ValueError:
            print("Invalid input. Please enter a valid number or 'q' to quit.")

    else:
        print("Insufficient balance to continue playing. Game over!")
    