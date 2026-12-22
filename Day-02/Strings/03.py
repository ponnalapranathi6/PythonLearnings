#Check whether a given string is a palindrome.
sentence = "Never odd or even"
sentence = sentence.lower()
sentence = sentence.replace(" ","")
sentence_rev = sentence[::-1]
if sentence == sentence_rev:
    print("it is a palindrome")
else:
    print("it is not a palindrome")

#Replace all spaces in a string with hyphens.
idiom = "once in a blue moon"
idiom = idiom.replace(" ","-")
print(idiom)