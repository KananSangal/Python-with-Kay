# Write a python program to translate a message into secret code language. Use the rules below to translate normal English into secret code language

# Coding:
# if the word contains atleast 3 characters, remove the first letter and append it at the end
#   now append three random characters at the starting and the end
# else:
#   simply reverse the string

# Decoding:
# if the word contains less than 3 characters, reverse it
# else:
#   remove 3 random characters from start and end. Now remove the last letter and append it to the beginning

# Your program should ask whether you want to code or decode

import random
import string

role = int(input("Do you want to code or decode any word?\nInput 1 for coding and 2 for decoding: "))

if role == 1: 
    word = input("\nEnter the word to code: ")
    if len(word) < 3:
        code = ""
        for i in range(len(word)-1,-1,-1):
            code += word[i]
        print(f"\nThe code for the word \"{word}\" is \"{code}\"")
    
    else:
        length = len(word)
        first = word[0]
        new_word = word[1:length] + first
        random_first = "".join(random.sample(string.ascii_letters, 3))
        random_last = "".join(random.sample(string.ascii_letters, 3))

        code_new = random_first + new_word + random_last
        print(f"\nThe code for the word {word} is {code_new}.")
elif role == 2:
    word = input("\nEnter the word to decode: ")
    
    if len(word) < 3:
        decode = ""
        for i in range(len(word)-1,-1,-1):
            decode += word[i]
        print(f"\nThe decode for the word \"{word}\" is \"{decode}\"")
    
    else:
        last = word[len(word)-4]
        new_word = word[3:(len(word))-4]
        real_word = last + new_word
        print(f"\nThe decode for the word \"{word}\" is \"{real_word}\".")


        



