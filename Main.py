import requests
query=input("What type of news are you interested in today?") 
api= "2d34c5f14c4e4779b1152fdc2b419982"

url=f"https://newsapi.org/v2/everything?q={query}&from=2026-11-21&sortBy=publishedAt&apiKey={api}"

print(url)

r=requests.get(url)
data=r.json()
articles=data["articles"]

for index,article in enumerate(articles):
    print(index+1,article["title"],article["url"])
    print("\n*****************************************\n")
