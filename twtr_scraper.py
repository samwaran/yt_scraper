import pandas as pd
from ntscraper import Nitter
import tkinter as tk
from tkcalendar import Calendar


scraper = Nitter()

root = tk.Tk()
root.title("My App")
root.geometry("300x200")

# 2. Add a widget (a label)
label = tk.Label(root, text="Hello, Tkinter!")
label.pack(pady=20)

# Add Calendar
cal = Calendar(root, selectmode = 'day',
               year = 2020, month = 5,
               day = 22)

cal.pack(pady = 20)

tk.Label(root, text="Username").grid(row=0, column=0)
tk.Label(root, text="No. of tweets").grid(row=1, column=0)
tk.Label(root, text="From date (YYYY-MM-DD)").grid(row=0, column=1)
tk.Label(root, text="To date (YYYY-MM-DD)").grid(row=1, column=1)


entry1 = tk.Entry(root)
entry2 = tk.Entry(root)

entry1.grid(row=0, column=1)
entry2.grid(row=1, column=1)

# 3. Start the application loop
root.mainloop()

"""
def get_tweet(user, no, from_date, to_date):
    tweets = scraper.get_tweets(user, number=no, since=from_date, until=to_date)
    df = pd.DataFrame()
    dummy_arr=[]
    for tweet in tweets['tweets']:
        data = [tweet['link'],tweet['text'], tweet['user']['name'], tweet['user']['username'], tweet['date'], tweet['stats']['likes'], tweet['stats']['retweets'], tweet['stats']['comments']]
        dummy_arr.append(data)

    df=pd.DataFrame(dummy_arr,columns=['link','text', 'to_name', 'to_username', 'date', 'likes', 'retweets', 'comments'])
    df.to_csv('data.csv', index=None)
    print("completed...100%")

user = str(input("Username: "))
no=int(input("No. of tweets: "))
from_date=str(input("From date (YYYY-MM-DD): "))
to_date=str(input("To date (YYYY-MM-DD): "))

get_tweet(user, no, from_date, to_date)
"""

