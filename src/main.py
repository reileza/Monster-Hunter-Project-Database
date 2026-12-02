#imports and libraries
import requests
import csv
from bs4 import BeautifulSoup, NavigableString, Tag
import re

#site of weapon info
swAxeURL = "https://monsterhunterrise.wiki.fextralife.com/Switch_Axe_Weapon_Tree"
repSwAxe = requests.get(swAxeURL)

swAxeData = BeautifulSoup(repSwAxe.text, 'html.parser')

def ignore_titles(tag):
    ignoreKeywords = {"Wiki", "Tree","Categories", "Category:", None}
    return tag.name == "a" and tag.get("title") not in ignoreKeywords

def weapon_parsing(wSite): #wSite = beautiful soup of weapon site
    count = 0
    # wTree = wSite.find_all("h3", class_="special", id=re.compile("Switch_Axe"))
    # print(wTree, "\n")

    # for wHeader in wSite.find_all("h3", class_="special", id=re.compile("Switch_Axe")):
    #     wTree = wHeader.find_all("a", href=True)
    #     for wData in wTree:
    #         wName = wData.get("title")
    #         print(wName)
        
    # wDatas = wSite.select('h3.special[id^="Switch Axe"]')


    # for wData in wSite.find_all("h3", class_="special"):

    # for wTree in wSite.find_all("a", href=True, title=re.compile("Tree"), limit=6)[1:]:
    #     print(wTree.get("title"))

    # for br in wSite.find_all('br'):
    #     nextS = br.next_sibling
    #     if not (nextS and isinstance(nextS, NavigableString)):
    #         continue
    #     nextS2 = nextS.next_sibling
    #     if (nextS2 and isinstance(nextS2, Tag) and nextS2.name == 'br'):
    #         text = str(nextS).strip()
    #         if text:
    #             print(nextS)


    span = wSite.find("span", attrs)

 
    for wData in wSite.select("li a", limit=2010)[85:]: #ignore the end and the beginning the blank spaces are counted in limit
        if(wData.text != ""):
            wName = wData.text
            # print(wName)
            

            # wDetails = wData.select_one('span[typeof = "mw:File"]')
            # if(wDetails != None):
            #     print(wDetails.get_text)
            # wDetails = wData.select('span[typeof= "mw:File"]')
            # # for i in wDetails:
            # #     if(i.text != None):
            # #         print(i.text)
            # if(wData.find_next("br") != None):
            #     wAtk = wData.find_next("br")
            #     print(wAtk.get_text())



    # for wList in wSite.find_all("li"):
    #     wName = wList.find("a", href = True)
    #     if(wName.get("title") != None):
    #         print(wName.get("title"))

    # for wData in wSite.find_all("a", href=True):
    #     wName = wData.get("title")
    #         print(wName)
        # for wData in wTree.find_all('a', href=True):
        #     print(wData.get("title"))
        # wName = wTree.get("title")
        # print(wName)

    # junk = wSite = wSite.find('a', href=True, title="Switch Axe")
    # junkTitle = junk.get("title")
    # print(junkTitle)
    # for wData in wSite.find_all('a', href=True): #find all <a href keyword
    #     wName = wData.get("title") #gets the title of the <a href -> weapon name

    #     if (wName != None):
    #         print(wName)
    #         count +=1





def main():
    weapon_parsing(swAxeData)

if __name__ == "__main__":
    main()