from adafruit_circuitplayground.express import cpx
import random
import time

score = 0

while True:
    try:
        deck = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"] * 4
        player_cards = []
        player_total = 0

        print("\n--- New Round (A = Hit, B = Stay) ---")

        while True:
            if cpx.button_a:
                print("Button A pressed!")
                while cpx.button_a:
                    time.sleep(0.1)

                if len(deck) == 0:
                    deck = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"] * 4
                card = deck.pop(random.randint(0, len(deck) - 1))
                player_cards.append(card)

                player_total = 0
                aces = 0
                for c in player_cards:
                    if c in ("J", "Q", "K"):
                        player_total += 10
                    elif c == "A":
                        player_total += 11
                        aces += 1
                    else:
                        player_total += int(c)
                while player_total > 21 and aces > 0:
                    player_total -= 10
                    aces -= 1

                print("Drew: {} | Total: {}".format(card, player_total))

            if cpx.button_b:
                print("Button B pressed! Your total: {}".format(player_total))
                while cpx.button_b:
                    time.sleep(0.1)
                break

            if player_total > 21:
                break

            if player_total == 21:
                break

            time.sleep(0.05)

        if player_total == 21:
            score += 2
            print("You got 21! Score: {}".format(score))
        elif player_total > 21:
            print("You busted! Score: {}".format(score))
        else:
            dealer_cards = []
            dealer_total = 0

            while True:
                if len(deck) == 0:
                    deck = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"] * 4
                d_card = deck.pop(random.randint(0, len(deck) - 1))
                dealer_cards.append(d_card)

                dealer_total = 0
                d_aces = 0
                for c in dealer_cards:
                    if c in ("J", "Q", "K"):
                        dealer_total += 10
                    elif c == "A":
                        dealer_total += 11
                        d_aces += 1
                    else:
                        dealer_total += int(c)
                while dealer_total > 21 and d_aces > 0:
                    dealer_total -= 10
                    d_aces -= 1

                print("Dealer drew: {} | Dealer total: {}".format(d_card, dealer_total))

                if dealer_total >= 17:
                    break
                if dealer_total > 21:
                    break

                time.sleep(0.5)

            if dealer_total > 21:
                score += 1
                print("You beat dealer! Score: {}".format(score))
            elif dealer_total == player_total:
                print("Your score remains the same, you tied w dealer. Score: {}".format(score))
            elif dealer_total > player_total:
                print("Your score remains the same, dealer is higher. Score: {}".format(score))
            elif dealer_total < player_total:
                score += 1
                print("You win, you are higher than dealer! Score: {}".format(score))

        time.sleep(1.5)

    except Exception as e:
        print("Error occurred: {}".format(e))
        time.sleep(0.5)