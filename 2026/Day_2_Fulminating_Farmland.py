import sys
from get_input import fetch_input
from collections import Counter

robot_program = fetch_input(2026, 2)
field = "roygbv" * 5000

distance = 0
program_marker = 0

# part_1
for position, char in enumerate(field):
    if position == 0 and char == "r":
        continue
    print(position, char)
    if char == robot_program[program_marker]:
        print("---***----")
        program_marker+=1
        distance=position

    print(f"Current Distanc Travelled - {distance}")

    if program_marker == len(robot_program):
        break

print(distance)

distance = 0
program_marker = 0
"roygbvroygbvroygbvroygbvroygbvroygbvroygbv"
# robot_program = "rvrv"
counts = Counter(robot_program)
repeating_sequence = "roygbv"
current = "r"
print(counts)
# part_2
# I need to make the first character always r, and keep incrementing until we run out of r's,
# then the next one can be o and keep doing o to o's until you run of out o's then do instruction to instruction only

while counts:
    if counts[current] == 1 and current == "r":
        distance +=6

    if current in counts:
        if counts[current] > 1:
            distance += 6 * counts[current]
        elif counts[current] == 1 and current != "r":
            distance += 6 * counts[current]
        del counts[current]

    for char in repeating_sequence[::-1]:
        if char in counts:
            current_index = repeating_sequence.index(current)
            next_index = repeating_sequence.index(char)

            jump = (next_index - current_index) % len(repeating_sequence)
            distance += jump
            counts[char] -=1
            current = char
            break

    if current in counts and counts[current] == 0:
        del counts[current]

print(distance)
