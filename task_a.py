import random

stall_positions = random.sample(range(1, 51), 10)
stall_positions.sort()

cow_count = 3

print("Stall Positions:", stall_positions)
print("Cow Count:", cow_count)


def distance_OK(stall_positions, distance, cow_count):
    cows_placed = 1
    previous_position = stall_positions[0]

    for current_position in stall_positions[1:]:
        if current_position - previous_position >= distance:
            cows_placed += 1
            previous_position = current_position

        if cows_placed >= cow_count:
            return True
        
    return False


def aggressiveCowsLinear(stall_positions, cow_count):
    max_distance = stall_positions[-1] - stall_positions[0]

    best_distance = 0
    for distance in range(1, max_distance + 1):

        if distance_OK(stall_positions, distance, cow_count):
            best_distance = distance

        else:
            break
    
    return best_distance

def aggressiveCowsBinary(stall_positions, cow_count):
    low = 1
    high = stall_positions[-1] - stall_positions[0]
    best_distance = 0

    while low <= high:
        mid_distance = (low + high) // 2

        if distance_OK(stall_positions, mid_distance, cow_count):
            best_distance = mid_distance
            low = mid_distance + 1

        else:
            high = mid_distance - 1

    return best_distance

linear_result = aggressiveCowsLinear(stall_positions, cow_count)
print("Linear search result:", linear_result)

binary_result = aggressiveCowsBinary(stall_positions, cow_count)
print("Binary search result:", binary_result)

