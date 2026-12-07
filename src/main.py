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
            wName = treeData.find("a", href=True).text
            rarity = treeData.find_next("td")
            attack = rarity.find_next_sibling("td")
            element = attack.find_next_sibling("td")
            affinity = element.find_next_sibling("td")
            defense = affinity.find_next_sibling("td")

            #only insect glaive has this stat
            if (weaponClass == "insect"):
                kinsect = defense.find_next_sibling("td")
                weaponList.insert(index, [
                    "'"+wName+"'",
                    rarity.text,
                    attack.text,
                    "'"+element.text+"'",
                    affinity.text,
                    defense.text,
                    kinsect.text
                ])
            else:
                #Make the weapon -> Class, Tree, Rarity, Attack, Element, Affinity, Defense
                weaponList.insert(index, [
                    "'"+wName+"'",
                    rarity.text,
                    attack.text,
                    "'"+element.text+"'",
                    affinity.text,
                    defense.text
                ])
        index += 1

    reverseList = weaponList[::-1] #.reverse() doesnt work -> messes with the index somehow
    return reverseList 

    
        
def write_data(weaponData, weaponClass):
    fileName = weaponClass + ".csv"
    mdPath = Path(__file__).parent / fileName

    last = len(weaponData) -1 
    with open(mdPath, "w", newline="") as file:
        if(weaponClass == "insect"):
            file.write("INSERT INTO " + weaponClass+" (name, rarity, attack, element, affinity, defense, kinsect, tree) VALUES \n")
        else:
            file.write("INSERT INTO " + weaponClass+" (name, rarity, attack, element, affinity, defense, tree) VALUES \n")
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
    #bow table insert ->
    bowSite = weapon_site("bows")
    bow = weapon_parsing(bowSite, "bow")
    write_data(bow, "bow")

    #charge blade
    cBladeSite = weapon_site("charge-blades")
    cBlade = weapon_parsing(cBladeSite, "cblade")
    write_data(cBlade, "charge_blade")

    #dual blade
    dBladeSite = weapon_site("dual-blades")
    dBlade = weapon_parsing(dBladeSite, "dBlade")
    write_data(dBlade, "dual_blade")

    #great sword
    # gSwordSite = weapon_site("great-swords")
    # gSword = weapon_parsing(gSwordSite, "gSword")
    # write_data(gSword, "great_sword")

    #gunlance
    gunlanceSite = weapon_site("gunlances")
    gunlance = weapon_parsing(gunlanceSite, "glance")
    write_data(gunlance, "gunlance")

    #hammers
    hammerSite = weapon_site("hammers")
    hammer = weapon_parsing(hammerSite, "hammer")
    write_data(hammer, "hammer")

    #heavy bowguns
    hBowgunSite = weapon_site("heavy-bowguns")
    hBowgun = weapon_parsing(hBowgunSite, "hBgun")
    write_data(hBowgun, "heavy_bowgun")

    #hunting Horns
    huntingHSite = weapon_site("hunting-horns")
    huntingH = weapon_parsing(huntingHSite, "huntingH")
    write_data(huntingH, "hunting_horn")

    #insect glaive
    iGlaiveSite = weapon_site("insect-glaives")
    iGlaive = weapon_parsing(iGlaiveSite, "insect")
    write_data(iGlaive, "insect_glaive")

    #lances
    lanceSite = weapon_site("lances")
    lance = weapon_parsing(lanceSite, "lance")
    write_data(lance, "lance")

    #light bowguns
    lBgunSite = weapon_site("light-bowguns")
    lBgun = weapon_parsing(lBgunSite, "lbgun")
    write_data(lBgun, "light_bowgun")

    #long swords
    # lSwordSite = weapon_site("long-swords")
    # lSword = weapon_parsing(lSwordSite, "lsword")
    # write_data(lSword, "long_sword")

    #switch axes
    sAxeSite = weapon_site("switch-axes")
    sAxe = weapon_parsing(sAxeSite, "switchAxe")
    write_data(sAxe, "switch_axe")

    #sword & shields
    swordShieldSite = weapon_site("sword-and-shields")
    swordShield = weapon_parsing(swordShieldSite, "swordShield")
    write_data(swordShield, "sword_shield")


if __name__ == "__main__":
    main()