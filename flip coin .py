import random 
def flip_coin():
    #return random choice b/w the two
    return random.choice(['H','T'])

num_tosses = 1000
heads_count = 0
#perform the simulation
for _ in range(num_tosses):
    if flip_coin() == 'H':
        heads_count +=1

probability_heads = heads_count / num_tosses
print(f"Out of{num_tosses} tosses, heads appeared {heads_count}times.")
print(f"Estimated probability of getting heads: {probability_heads:.2f}")