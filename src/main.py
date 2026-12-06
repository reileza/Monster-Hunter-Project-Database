#imports and libraries
from curl_cffi import requests #the website is protected -> mimic real browser's TLS handshake
import csv
from bs4 import BeautifulSoup, NavigableString, Tag
import re

#site of weapon info
# weaponURL = "https://www.grindosaur.com/en/games/monster-hunter-rise/weapons/" + "bows"
# requestURL = requests.get(weaponURL, impersonate="chrome")
# weaponSiteData = BeautifulSoup(requestURL.text, 'html.parser')

def weapon_site(weaponClass):
    weaponURL = "https://www.grindosaur.com/en/games/monster-hunter-rise/weapons/" + weaponClass
    requestURL = requests.get(weaponURL, impersonate="chrome")
    weaponSiteData = BeautifulSoup(requestURL.text, 'html.parser')

    return weaponSiteData

def weapon_parsing(wSite): #wSite = beautiful soup of weapon site
    for wTableData in wSite.find_all("tbody"):
        
        wTree = wTableData.find_all("td", class_="text--left",limit=1)

        for treeData in wTree:
            treeName = treeData.find("a", href=True).text
            rarity = treeData.find_next("td")
            attack = rarity.find_next_sibling("td")
            element = attack.find_next_sibling("td")
            affinity = element.find_next_sibling("td")
            defense = affinity.find_next_sibling("td")

            print(treeName)
            print(defense.text)


        


def main():
    # weapon_parsing(weaponSiteData)
    weapon_parsing(weapon_site("bows"))

if __name__ == "__main__":
    main()