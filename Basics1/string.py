text = "python"
#negative indexing
print(text[-1])
#length of string
print(len(text))
#looping through string
for i in text:
    print(i)
    #looping using range
for i in range(len(text)):
    print(text[i])
#checking that something is there or not in the input
## "in " keyword to find true or flase
if "p" in text:
    print("p is present")
if "a" in text:
    print("a is present")
# slicing  string[start:end]
print(text[:])
print(text[:5])
print(text[:6])
print(text[:4])
print(text[0:6])
print(text[1:4])
#changing cases 
print(text.upper())
print(text.lower())
print(text.capitalize())
print(text.title())
#strip removes spaces from the beginning and ending
print(text.strip())
#replacing characters
name ="i like java"
print(name.replace("java","mani"))
#spliting a string
print(name.split())
#joining a string 
words = "".join(name)
print(words)
#finding a character in which index
print(text.find("p"))
#count in text
alphabets = "you arerrrrr a donkerrrrr"
print(alphabets.count("r"))
#is alphabet or digit or numbers in string 
lohitha = "anju"
print(lohitha.isalpha())
tv = "12358979"
print(tv.isdigit())
maths = "lohitha34568"
print(maths.isalnum())
#string concatenation
first = "hello"
second ="world"
result = first+"  "+second
print(result)
#repeating a string
print(text * 7)
#f strings "one of easy way to put variables inside strings "
stlye = "ujjwal reddy"
age = "4"
print(f"my stlye is {stlye} and i am {age} years old boy .")
#string are immutable : means you cannot dircetly change one character of a string 
#creat new string 
text="j"+text[1:]
print(text)
#escape characters
sen = "i am learning\"pyhton\""
print(sen)
#each character of string with index
for i in range(len(text)):
    print(i,text[i])


