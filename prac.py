st = input ("enter message:")
words = st.split(" ")
coding= True
coding = input("1 for coding or 0 for decoding:")
coding= True if (coding =="1") else False
if(coding):
    nwords =[]
    for word in words:
        if(len(word)>=3):
            r1= "vghg"
            r2="ghggh"
            nword = r1+word[1:] + word + r2
            nwords.append(nword)
        else:
            nwords.append(word[::-1])
    print("  ".join(nwords))
else:
    nwords = []
    for word in words:
        if len (word)>=3:
            stword = word[3:-3]
            srnew = stword[-1] + stword[:-1]
        else: nwords.append(word[::-1])