text= input("Enter a paragraph:")
words=len(text.split())
characters=len(text)
vowels=0
consonants=0
spaces=0
specialchar=0
for i in text:
    if i.lower() in "aeiou":
        vowels+=1
    elif i.isalpha():
        if i.isalpha():
          consonants+=1
    elif i==" ":
        spaces+=1
    else:
        specialchar+=1
print("Number of words:",words)
print("Number of vowels:",vowels)
print("Number of consonants:",consonants)
print("Number of spaces:",spaces)
print("Number of specialchar:",specialchar)
print("Number of characters:",characters)