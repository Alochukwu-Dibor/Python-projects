#First certification project
def arithmetic_arranger(problems, show_answers = False):
    top_pieces = []
    bottom_pieces = []
    dash_pieces = []
    answer_pieces = []

    if len(problems) > 5:
        return "Error: Too many problems."
    for problem in problems:
        tokens = problem.split()
        if len(tokens) != 3:
            return "Error: problem should be in the correct format."
        
        a, op, b = tokens[0], tokens[1], tokens[2]
        if op not in ['+', '-']:
            return "Error: Operator must be '+' or '-'."
        if not a.isdigit() or not b.isdigit():
            return "Error: Numbers must only contain digits."
        if len(a) > 4 or len(b) > 4:
            return "Error: Numbers cannot be more than four digits."
        width = max(len(a), len(b)) + 2
        top_piece = a.rjust(width)
        bottom_piece = op + b.rjust(width - 1)
        dash_piece = '-' * width

        top_pieces.append(top_piece)
        bottom_pieces.append(bottom_piece)
        dash_pieces.append(dash_piece)

        if show_answers:
            if op == '+':
                result = int(a) + int(b)
            else:
                result = int(a) - int(b)
            answer_pieces.append(str(result).rjust(width))
    top_line = '    '.join(top_pieces)
    bottom_line = '    '.join(bottom_pieces)
    dash_line = '    '.join(dash_pieces)

    if show_answers:
        answer_line = '    '.join(answer_pieces)
        arranged_problems = top_line + '\n' + bottom_line + '\n' + dash_line + '\n' + answer_line
    else:
        arranged_problems = top_line + '\n' + bottom_line + '\n' + dash_line

    return arranged_problems


print(arithmetic_arranger(["1 + 2", "1 - 9380"]))
print(arithmetic_arranger(["3 + 855", "3801 - 2", "45 + 43", "123 + 49"]))
print(arithmetic_arranger(["11 + 4", "3801 - 2999", "1 + 2", "123 + 49", "1 - 9380"]))
print(arithmetic_arranger(["44 + 815", "909 - 2", "45 + 43", "123 + 49", "888 + 40", "653 + 87"]))
print(arithmetic_arranger(["24 + 85215", "3801 - 2", "45 + 43", "123 + 49"]))
print(arithmetic_arranger(["98 + 3g5", "3801 - 2", "45 + 43", "123 + 49"]))
print(arithmetic_arranger(["3 + 855", "988 + 40"], True))
print(arithmetic_arranger(["32 - 698", "1 - 3801", "45 + 43", "123 + 49", "988 + 40"], True))                    

