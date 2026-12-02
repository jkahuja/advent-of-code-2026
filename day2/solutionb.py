import sys
import itertools

program_input = sys.stdin.read().strip()


path = "roygbv"


optimal = {
    'r': 'rvbgyo',
    'o': 'orvbgy',
    'y': 'yrovbg',
    'g': 'gyorvb',
    'b': 'bgyorv',
    'v': 'vbgyor'
}

cur_letter = 'r'
distance = 0

while program_input:
    ordering = optimal[cur_letter]
    for letter in ordering:
        if letter in program_input:
            program_input = program_input.replace(letter, '', 1)
            cur_ind = path.index(cur_letter)
            new_ind = path.index(letter)
            if new_ind > cur_ind:
                distance += (new_ind - cur_ind)
            else:
                distance += len(ordering) - cur_ind + new_ind
            cur_letter = letter
            break

print(distance)
