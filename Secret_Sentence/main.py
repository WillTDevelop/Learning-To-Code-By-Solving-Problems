import re

sentence = str(input())

vowels = "aeiou"
for vowel in vowels:
    sentence = re.sub(f"{vowel}p{vowel}", vowel, sentence)

print(sentence)