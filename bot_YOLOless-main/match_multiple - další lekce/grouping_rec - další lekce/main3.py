import cv2 as cv #as není potřeba, jde o preferenci / image processing
import numpy as np # numpy = práce se souřadnicemi a automatizace
#--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
#jak najít jehlu v senu a označit jí
#--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
haystack_img = cv.imread("albion_farm.jpg", cv.IMREAD_UNCHANGED) # "seno" kde hledáme
needle_img = cv.imread("cabbage.jpg", cv.IMREAD_UNCHANGED) # co hledáme v "senu"


result = cv.matchTemplate(haystack_img, needle_img, cv.TM_CCOEFF_NORMED) #matchtemplate porovná seno vs co hledáme a využijeme k tomu cv.TM_CCOEFF_NORMED / kouknou se na https://docs.opencv.org/4.11.0/ 4.11 / image processing a object detection

#print(result)


threshold = 0.46 
locations = np.where(result >= threshold) #vrátí nám minimální value (černý pixely a max bilé pixely + jejich lokace) 0 až 1
#print(locations)

locations = list(zip(*locations[::-1])) #převrátí souřadnice a udělá z nich list / prochází všechny lokace a dává je do listu / důvod proč obracíme souřadnice je ten, že matchTemplate vrací souřadnice v obráceném pořadí (y, x) a my je potřebujeme v pořadí (x, y) pro kreslení obdélníků na obrázek. Takže to uděláme pomocí zip(*locations[::-1]), což převrátí pořadí souřadnic a vytvoří z nich list.
#print(locations)

rectangles = [] #prázdný list pro obdélníky
for loc in locations:
    rect=[int(loc[0]), int(loc[1]), int(needle_img.shape[1]), int(needle_img.shape[0])] #získáme souřadnice x a y a přidáme šířku a výšku needle_img
    rectangles.append(rect) #přidáme do listu obdélníků
    rectangles.append(rect)


rectangles, weights =cv.groupRectangles(rectangles, 1, 0.2) #groupRectangles vezme list obdélníků a zredukuje je na jeden obdélník / 1 = kolik obdélníků se má spojit do jednoho / 0.2 = tolerance pro spojení obdélníků (čím menší číslo, tím přísnější)
# groupRectangles je funkce, která slouží k seskupení obdélníků do jednoho obdélníku, pokud se překrývají. Tímto způsobem se odstraní duplicitní obdélníky a zůstane pouze jeden obdélník pro každou shodu.
print(rectangles)

if len(rectangles): #pokud je v listu něco
    print("tresholdu odpovídá: ")

    needle_w = needle_img.shape[1] #vrací rozměry shody vodorovně / určeno [1]
    needle_h = needle_img.shape[0] # výška obrázku [0]
    line_color = (0, 0, 255) # barva čáry
    line_type = cv.LINE_4 #typ čáry
    
    for (x, y, w, h) in rectangles: #procházíme všechny obdélníky a dáváme je do listu / x, y = levý horní roh / w, h = šířka a výška
        #print(x, y, w, h) #pro debugování
        top_left = (x, y) # max loc = levý horní roh s nejlepší shodou / obsahuje souřadnice x a y odtum začneme kreslit obdelník
        bottom_right = (x +w, y + h) #souřadnice dolního pravého rohu
        #bottom_right = (top_left[0] + needle_w, top_left[1] + needle_h)
        cv.rectangle(haystack_img, top_left, bottom_right,
                    line_color, thickness=1, lineType=line_type) #vezmeme top left a bottom right a nareslíme v těchto souřadnicích  obdelník
    cv.imshow("matches", haystack_img) #ukáže výsledek porovnáním templatem / debug window
    cv.waitKey(0) #čeká na stisknutí klávesy

else:
    print("nenašel jsem nic v rámci nastaveného tresholdu")

#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------



#grouping - https://docs.opencv.org/4.2.0/d5/d54/group__objdetect.html#ga3dba897ade8aa8227edda66508e16ab9