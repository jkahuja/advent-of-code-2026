import sys
import copy

buttons = sys.stdin.read().strip().split('] [')
buttons[0] = buttons[0][1:]
buttons[-1] = buttons[-1][:-1]

def act_on_num(cur_num, button):
    if button.isdigit():
        if cur_num == 0:
            return int(button)
        return int(str(cur_num) + button)
    if button[0] == '*':
        return cur_num * int(button[1:])
    if button[0] == '/':
        return int(cur_num / int(button[1:]))
    if '->' in button:
        button = button.split('->')
        cur_num_str = str(cur_num)
        cur_num_str = cur_num_str.replace(button[0], button[1])
        return int(cur_num_str)
    if button == 'oct':
        return int(oct(cur_num)[2:])
    cur_num_str = str(cur_num)
    if len(cur_num_str) == 1:
        return 0
    return int(cur_num_str[0:-1])

cur_nums = [0]
distinct_nums = set()
while cur_nums:
    new_nums = []
    for cur_num in cur_nums:
        for button in buttons:
            new_num = act_on_num(cur_num, button)
            if new_num not in distinct_nums and len(str(new_num)) <= 4:
                new_nums.append(new_num)
                distinct_nums.add(new_num)
    cur_nums = new_nums
        
print(sorted(distinct_nums))
sum = 0
for num in distinct_nums:
    sum += num
print(sum) 

