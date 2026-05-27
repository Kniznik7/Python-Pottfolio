import random
tortoise_wins = 0
hare_wins = 0
finish_line = 50  #Finish Line
	 #Starting Position
is_hare_asleep = False #Hare starts Awake

#We need to keep track of the racer’s wins as the simulations runs
for i in range(100000):
    tortoise_pos = 0
    hare_pos = 0
    while tortoise_pos < finish_line and hare_pos < finish_line:
        tortoise_move = random.randint(1,3)
        tortoise_pos = tortoise_move + tortoise_pos
        asleep_chance = random.randint(1,100)
        if asleep_chance <= 80:
            is_hare_asleep = True
        else:
            is_hare_asleep = False
        if is_hare_asleep == False:
            hare_move = random.randint(1,10)
            hare_pos = hare_move + hare_pos
    if tortoise_pos >= finish_line:
        tortoise_wins = tortoise_wins + 1
    elif hare_pos >= finish_line:
        hare_wins = hare_wins + 1

print(f"🐢 Tortoise Wins: {tortoise_wins} / 🐇 Hare Wins: {hare_wins}")

#Do not print the individual races anymore, instead print the results of 100,000 races
