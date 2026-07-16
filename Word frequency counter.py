#word frequency counter

sent = input("Enter a sentence: ")
words = sent.split()
freq = {}
for word in words:
    word = word.lower()
    if word in freq:
        freq[word] += 1
    else:
        freq[word] = 1  
        
for word, count in freq.items():
    print(f"{word}: {count}")
 


