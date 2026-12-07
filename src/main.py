#imports and libraries
from curl_cffi import requests #the website is protected -> mimic real browser's TLS handshake
from bs4 import BeautifulSoup
from pathlib import Path
from tabulate import tabulate
import csv

#site of weapon info
def weapon_site(weaponClass):
    weaponURL = "https://www.grindosaur.com/en/games/monster-hunter-rise/weapons/" + weaponClass
    requestURL = requests.get(weaponURL, impersonate="chrome") #website is protected so need to simulate using the site
    weaponSiteData = BeautifulSoup(requestURL.text, 'html.parser')

    return weaponSiteData

def weapon_parsing(wSite, weaponClass): #wSite = beautiful soup of weapon site 
    weaponList = []
    index = 0

    for wTableData in wSite.find_all("tbody"):
        
        wTree = wTableData.find_all("td", class_="text--left")
        for treeData in wTree:
            treeName = treeData.find("a", href=True).text
            rarity = treeData.find_next("td")
            attack = rarity.find_next_sibling("td")
            element = attack.find_next_sibling("td")
            affinity = element.find_next_sibling("td")
            defense = affinity.find_next_sibling("td")

            #Make the weapon -> Class, Tree, Rarity, Attack, Element, Affinity, Defense
            weaponList.insert(index, [
                "'"+weaponClass+"'",
                "'"+treeName+"'",
                rarity.text,
                attack.text,
                "'"+element.text+"'",
                affinity.text,
                defense.text
            ])
        index += 1
    return weaponList

    
        
def write_data(weaponData, weaponClass):
    mdPath = Path(__file__).parent / "weapons.csv"

    last = len(weaponData) -1 
    with open(mdPath, "a", newline="") as file:
        file.write("INSERT INTO " + weaponClass+" (class, tree, rarity, attack, element, affinity, defense) VALUES \n")
        count = 0
        for row in weaponData:
            formatRow = f"({', '.join(map(str, row))}),\n"
            formatLastRow = f"({', '.join(map(str, row))});\n"
            if(count == last):
                file.write(formatLastRow)
            else:
                file.write(formatRow)    
            count +=1


def main():
    # weapon_parsing(weaponSiteData)
    bowSite = weapon_site("bows")
    bow = weapon_parsing(bowSite,"Bow")
    write_data(bow, "Bow")

if __name__ == "__main__":
    main()