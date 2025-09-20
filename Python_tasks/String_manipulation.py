#Reverse a string
'''text = 'A man a plan a canal Panama'
new_text = ''
for i in text:
    new_text = i + new_text
    print(new_text)

#alternative approach 1
reversed_text = ''.join(reversed(text))
print(reversed_text)

#alternative 2
text_2 = text[::-1]
print(text_2.lower())

#Rotate by 3
Rotated_text = text[3:] + text[:3]
print(Rotated_text)

#check palindrome
def is_palindrome(text):
    text2 = text.lower().replace(' ','')
    if text2 == text2[::-1]:
        print(f'{text} is a palindrome')
    else:
        print(f'{text} is not a palindrome')
is_palindrome('Alochukwu')

#count vowels and consonants
def count_vow_con(text):
    count_1 = 0
    count_2 = 0
    for char in text.lower().replace(' ',''):
        if char in 'aeiou':
            count_1 += 1
        else:
            count_2 += 1
    print(f'consanants = {count_2}')    
    print(f'vowels = {count_1}')   
count_vow_con('Toilet') 

#Capitalize every word
text = 'the quick brown fox'
text = text.upper()
print(text)
#Find the longest word
def longest_word(sentence):
    words = sentence.split()
    longest = max(words, key=len)
    return longest
print(longest_word('I love string man'))
#word frequency counter
def word_counter(sentence):
    words = sentence.split()
    freq = {}  # dictionary to hold word counts
    for word in words:
        if word in freq:
            freq[word] += 1
        else:
            freq[word] = 1
    for word, count in freq.items():
        print(f'{word} appears {count} times')
word_counter('the cat and the hat')
#remove duplicates
def remove_duplicates(text):
    result = ''
    for char in text:
        if char not in result:
            result += char
    print(result)
remove_duplicates('programming')

#Caesar cipher
def caesar_cipher(sentence, mode = 'encrypt'):
    shift = 3
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    new_sentence = sentence.lower()
    result = ''
    for char in new_sentence:
        if char in alphabet:
            index = alphabet.index(char)
            if mode == 'encrypt':
                new_index = (index + shift) % 26
            elif mode == 'decrypt':
                new_index = (index - shift) % 26 
            else:
               print(f'Mode must be decrypt or encrypt')
            result += alphabet[new_index]
        else:
            result += char
    return result
print(caesar_cipher('Khoor', mode = 'decrypt'))'''


