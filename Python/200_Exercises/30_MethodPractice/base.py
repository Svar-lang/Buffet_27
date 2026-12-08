#-------------Methods-------------
# This method should return the largest of 3 integers
def largestOfThree(x, y, z):
    # Code here
    if x > y and x > z:
        return x
    if y > x and y > z:
        return y
    if z > x and z > y:
        return z
# This method should combine all the words in the list into a sentence with spaces between
def formSentence(wordList):
    # Code here 
    sent = ""
    for i in range(0, len(wordList)):
        sent = sent + " " + wordList[i]
    return sent
# This method should combine all the words in the list in reverse into a sentence with spaces between
def reverseSentence(wordList):
    # Code here
    sent = ""
    for i in range(len(wordList)-1, -1, -1):
        sent = sent + " " + wordList[i]
    return sent
#--------------Code--------------
a = int(input("Enter a number: "))
b = int(input("Enter another number: "))
c = int(input("Enter another number: "))

ans = largestOfThree(a, b, c)
print("The largest of the three numbers is " + str(ans))
print()

words = ["This", "will", "become", "the", "coolest", "sentence", "yahoo"]
sentence = formSentence(words)
print(sentence)

print()
print("The same sentence backwards!")
sentence = reverseSentence(words)
print(sentence)