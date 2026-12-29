from textblob import TextBlob

name = input("Enter your Name: ")

while True:
    s = input("Sentence (or 'exit'): ")
    if s.lower() == 'exit':
        print("Bye!", name)
        break
    p = TextBlob(s).sentiment.polarity
    if p > 0:
        print("It's a positive sentence. \U0001F642",p)
    elif p < 0:
        print("It's a negetive sentence.\U0001F641",p)
    else:
        print("It's a neutral sentence.\U0001F610",p)
