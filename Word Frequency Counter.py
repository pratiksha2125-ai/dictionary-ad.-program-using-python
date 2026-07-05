

text=input("Entr a sentence:").lower().split()
freq={}

for word in text:
    freq[word]=freq.get(word,0)+1

print("\n world frquency")
for k,v in freq.items():
    print(k," :",v)