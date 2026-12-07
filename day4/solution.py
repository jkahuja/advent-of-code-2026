import sys
import itertools

num_instructions = 0

for barcode in sys.stdin:
    original_barcode = barcode.strip()
    num_question_marks = barcode.count("?")
    if num_question_marks == len(barcode) or num_question_marks == len(barcode) - 1:
        num_instructions += 1
        print(1)
    else:
        replacements = itertools.combinations_with_replacement(
            "".join(set(original_barcode.replace("?", ""))), num_question_marks
        )
        min_instructions = 1_000_000
        for replacement in replacements:
            perms = itertools.permutations(replacement)
            for perm in perms:
                barcode = original_barcode
                for r in perm:
                    barcode = barcode.replace("?", r, 1)
                instr_iter = 0
                sequence = ""
                for i, ch in enumerate(barcode):
                    if not sequence or ch != sequence[0]:
                        sequence += ch
                        continue
                    might_be_substring = True
                    for j in range(i, len(barcode), len(sequence)):
                        if barcode[j : j + len(sequence)] != sequence:
                            if j + len(sequence) >= len(barcode):
                                if barcode[j:] != sequence[0 : len(barcode[j:])]:
                                    might_be_substring = False
                                    break
                            else:
                                might_be_substring = False
                                break
                    if might_be_substring:
                        instr_iter += len(sequence)
                        break
                    sequence += ch
                if sequence == barcode:
                    instr_iter += len(barcode)
                min_instructions = min(min_instructions, instr_iter)
                # print(barcode, min_instructions)
        print(min_instructions)
        num_instructions += min_instructions

print(num_instructions)
