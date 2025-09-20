#Luhn Algorithm
def card_number_validation(card_number):
    card_number_new = card_number.replace(' ','')
    if not card_number_new.isdigit():
        return False
    reversed_card_number = card_number_new[::-1]
    digits = reversed_card_number[::2]
    second_digits = reversed_card_number[1::2]
    sum_of_digits = 0
    sum_of_second_digits = 0
    for digit in second_digits:
        new_second_digits = int(digit) * 2
        if new_second_digits >= 10:
            new_second_digits -= 9
        sum_of_second_digits += new_second_digits
    for num in digits:
        sum_of_digits += int(num)
    total = sum_of_digits + sum_of_second_digits
    return total % 10 == 0

card = '5399 4122 7546 6634'
is_valid = card_number_validation(card)
if is_valid:
     print(f'Your card number: {card} is valid!')
else:
    print(f'Your card number: {card} is invalid!')


  