from adafruit_circuitplayground.express import cpx
import random
import time
player_total = 0
score = 0
while True:
    if cpx.button_a:
        print("Button A pressed!")
        but_a = random.randint(1,10)
        while cpx.button_a:
            time.sleep(1)
        player_total += but_a


    if cpx.button_b:
        print("your total:", player_total)
        break

    if player_total > 21:
        break

    if player_total == 21:
        break

if player_total == 21:
    score += 2
elif player_total > 21:
    print("you busted")

else:
    dealer_total = 0
    while True:
        dealer_num = random.randint(1,10)
        dealer_total += dealer_num
        if dealer_total >= 17:
            break
        if dealer_total > 21:
            break

    if dealer_total > 21:
        score += 1
        print("yoU beat dealer {score}".format(score=score))

    elif dealer_total == player_total:
        score = score
        print("your score remains the same, you tied w dealer {score}".format(score=score))

    elif dealer_total > player_total:
        score = score
        print("your score remains the same, dealer is higher {score}".format(score=score))

    elif dealer_total < player_total:
        score += 1
        print("your win, ur higher than dealer {score}".format(score=score))

