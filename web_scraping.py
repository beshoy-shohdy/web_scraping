import requests
from bs4 import BeautifulSoup as bs
import csv

y = input("Enter match's date in format (mm/dd/yyyy): ")
page = requests.get(f"https://www.yallakora.com/match-center?date={y}#days")

def main(page):
    src = page.content
    soup = bs(src,"lxml")
    champ = soup.find_all("section",{'class': 'mtchCntrContainer maxWidth'})

    x = []

    def match_info(section, champ2):
        match_info = section.find_all("div", {'class': 'teamsData'}) 
        for i in match_info:  
            teama = i.find("div", {'class': 'teams teamA'}).text.strip() 
            teamb = i.find("div", {'class': 'teams teamB'}).text.strip() 
            t = i.find("span", {'class': 'time'}).text.strip()
            result = i.find_all("span",{"class": 'score'})
            score = f"{result[0].text.strip()} -- {result[1].text.strip()}"
            if teama and teama!=-1 and teamb and teamb!=-1 and t and t!=-1 and result[0] and result[0]!=-1 and result[1] and result[1]!=-1:
                x.append({"البطوله": champ2.text.strip(), "الفريق الاول": teama, "الفريق التاني": teamb, "النتيجه": score, "الوقت": t})

    def info(champ_list):
        for section in champ_list.contents:
            h2 = section.find("h2")
            if h2 and h2!=-1:
                match_info(section,h2)
    info(champ[0])
                    
    key = x[0].keys()

    with open("C:/Users/besho/OneDrive/Desktop/match_info.csv", 'w', newline='', encoding='utf-8-sig') as outfile: # change me 
        dict = csv.DictWriter(outfile, key)
        dict.writeheader()
        dict.writerows(x)
        print("pass")

main(page)
