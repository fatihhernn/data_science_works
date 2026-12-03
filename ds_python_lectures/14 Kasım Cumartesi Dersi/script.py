#%%
import random
random.seed(320)
#%% Problem definition
nItems = 100

# How to generate a random number between a and b
# a + (b-a)*random

# weights are random between 5 and 20
weights = [5 + (20-5)*random.random() for _ in range(nItems)]
cBag = int(0.6 * sum(weights))
# weights[-1] = 100000000

# values are random between 50 and 90
values = [random.randint(50, 90) for _ in range(nItems)]
# values[-1] = 50000000

# Weight capacity of the bag
# print(weights)
# print(values)
# print(cBag)


#%% Algorithm 1: Choose the items based on their values (sort based on the values and then choose)
sorted_values = sorted(enumerate(values), key=lambda x: x[1], reverse=True)
print(sorted_values)
items_in_bag = []
weights_in_bag = 0
value_in_bag = 0
for i in range(len(sorted_values)):
    weights_in_bag += weights[sorted_values[i][0]]
    if weights_in_bag <= cBag:
        items_in_bag.append(sorted_values[i][0])
        value_in_bag += values[i]
    else:
        weights_in_bag -= weights[sorted_values[i][0]]

print("**************************** Algorithm 1 ****************************")
print("Total Bag Weight is:", cBag)
# print("Items taken are:", items_in_bag)
print("Weight of the bag is:",weights_in_bag)
print("Value of the bag is:", value_in_bag)

#%% Algorithm 2: Choose the items based on the ratio of their values to weights
values_to_weights = [values[i]/weights[i] for i in range(len(values))]

sorted_values = sorted(enumerate(values_to_weights), key=lambda x: x[1], reverse=True)
print(sorted_values)
items_in_bag = []
weights_in_bag = 0
value_in_bag = 0
for i in range(len(sorted_values)):
    weights_in_bag += weights[sorted_values[i][0]]
    if weights_in_bag <= cBag:
        items_in_bag.append(sorted_values[i][0])
        value_in_bag += values[i]
    else:
        weights_in_bag -= weights[sorted_values[i][0]]

print("**************************** Algorithm 2 ****************************")
print("Total Bag Weight is:", cBag)
# print("Items taken are:", items_in_bag)
print("Weight of the bag is:",weights_in_bag)
print("Value of the bag is:", value_in_bag)

#%% Genetic Algorithm
print("**************************** Genetic Algorithm  ****************************")


nGeneration = 500
nPopulation = 200
nCrossover = 50
nMutation = 30
population = []
# Initial solution
for i in range(nPopulation):
    pop = [random.randint(0,1) for j in range(nItems)]
    value_of_pop = sum([pop[j]*values[j] for j in range(nItems)])
    weight_of_pop = sum([weights[j]*pop[j] for j in range(nItems)])
    feasibility = True
    if weight_of_pop > cBag:
        feasibility = False
        value_of_pop =- 10 * (weight_of_pop - cBag)

    population.append({"pop":pop, "value_of_pop":value_of_pop, "weight_of_pop":weight_of_pop,"feasibility":feasibility})


# Step 1: Sort the population based on the values
population = sorted(population, key=lambda x: x["value_of_pop"], reverse=True)

for iter in range(nGeneration):

    # Step 2: Take two parents while giving the better parents a higher chance (Tournament, Roulette Wheel) and do cross
    # over

    for _ in range(nCrossover):
        parent1 = population[random.randint(0,nPopulation-1)]
        parent2 = population[random.randint(0,nPopulation-1)]
        child1_pop = parent1["pop"]
        child2_pop = parent2["pop"]
        place_to_cut = random.randint(0,len(child1_pop)-1)
        child1_pop, child2_pop = (child1_pop[:place_to_cut] + child2_pop[place_to_cut:], child2_pop[:place_to_cut]
                                  + child1_pop[place_to_cut:])
        value_of_child1_pop = sum([child1_pop[j]*values[j] for j in range(nItems)])
        weight_of_child1_pop = sum([weights[j]*child1_pop[j] for j in range(nItems)])
        feasibility = True
        if weight_of_child1_pop > cBag:
            feasibility = False
            value_of_child1_pop = - 10 * (weight_of_pop - cBag)

        population.append({"pop":child1_pop, "value_of_pop":value_of_child1_pop, "weight_of_pop":weight_of_child1_pop,
                           "feasibility":feasibility})


        value_of_child2_pop = sum([child2_pop[j]*values[j] for j in range(nItems)])
        weight_of_child2_pop = sum([weights[j]*child2_pop[j] for j in range(nItems)])
        feasibility = True
        if weight_of_child2_pop > cBag:
            feasibility = False
            value_of_child2_pop = - 10 * (weight_of_pop - cBag)

        population.append({"pop":child2_pop, "value_of_pop":value_of_child2_pop, "weight_of_pop":weight_of_child2_pop,
                           "feasibility":feasibility})


    # Step 3: Choose good parents and mutate
    for _ in range(nMutation):
        parent1 = population[random.randint(0,nPopulation-1)]
        child1_pop = parent1["pop"][::-1]
        value_of_child1_pop = sum([child1_pop[j]*values[j] for j in range(nItems)])
        weight_of_child1_pop = sum([weights[j]*child1_pop[j] for j in range(nItems)])
        feasibility = True
        if weight_of_child1_pop > cBag:
            feasibility = False
            value_of_child1_pop = - 10 * (weight_of_pop - cBag)

        population.append({"pop":child1_pop, "value_of_pop":value_of_child1_pop, "weight_of_pop":weight_of_child1_pop,
                           "feasibility":feasibility})


    # Step 4: Sort and truncate
    population = sorted(population, key=lambda x: x["value_of_pop"], reverse=True)
    population = population[:nPopulation]
    best_sol = population[0]
    best_value = best_sol["value_of_pop"]
    feasibility = "Feasible" if best_sol["feasibility"] else "Infeasible"
    print("Iteration ", iter, "Best Value is: ", best_value, "The answer is:",feasibility)
    pause = 100


    # I need a function
    # I need a better parent selection algorithm
    # I want you to report the solutions of 3 versions of GA for 10 different version