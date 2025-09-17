from textblob import TextBlob
import colorama
from colarama import Fore,Style

colorama.init()

user = input("Enter sentence>>>")

blob = TextBlob(user)

sentiment = blob.sentiment.polarity)


