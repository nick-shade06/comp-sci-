# Gym Time Optimizer
print("=== GYM TIME OPTIMIZER ===")
print()

# Get number of gyms
num_gyms = int(input("How many gyms do you want to compare? "))
print()

# Initialize variables for tracking the best gym
best_gym_name = ""
shortest_time = 999999.0

# Collect gym information
gym_count = 1
while gym_count <= num_gyms:
    print("Gym #" + str(gym_count))
    gym_name = input("  Gym name: ")
    travel_time = float(input("  Travel time (minutes): "))
    
    # Check if this is the fastest gym so far
    if travel_time < shortest_time:
        shortest_time = travel_time
        best_gym_name = gym_name
    
    gym_count = gym_count + 1
    print()

# Get target sets
target_sets = int(input("How many sets do you want to do? "))
print()

# Calculate workout details
round_trip_time = shortest_time * 2.0
time_per_set = 3.5
workout_time = float(target_sets) * time_per_set
total_time = round_trip_time + workout_time

# Calculate maximum possible sets in 60 minutes
available_time = 60.0
workout_time_available = available_time - round_trip_time
max_sets = int(workout_time_available / time_per_set)

# Display results
print("===== RESULTS =====")
print()
print("Best gym: " + best_gym_name)
print("Travel time (one way): " + str(shortest_time) + " minutes")
print("Round trip time: " + str(round_trip_time) + " minutes")
print()
print("For " + str(target_sets) + " sets:")
print("  Workout time: " + str(workout_time) + " minutes")
print("  Total time: " + str(total_time) + " minutes")
print()
print("Maximum sets possible in 60 min: " + str(max_sets) + " sets")
print("Time available for workout: " + str(workout_time_available) + " minutes")
