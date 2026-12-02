import sys

program = sys.stdin.read().strip()

distance =  0

ordering = "roygbv"

cur_ind = 0

for ch in program:
    new_ind = ordering.index(ch)      
    if new_ind > cur_ind:
        distance += (new_ind - cur_ind)
    else:
        distance += len(ordering) - cur_ind + new_ind
    cur_ind = new_ind
    

print(distance)
         
