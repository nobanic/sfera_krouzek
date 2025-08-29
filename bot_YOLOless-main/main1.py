import cv2 as cv #as není potřeba, jde o preferenci / image processing
import numpy as np # numpy = automatizace
#jak najít jehlu v senu a označit jí
#--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
haystack_img = cv.imread("albion_farm.jpg", cv.IMREAD_UNCHANGED) # "seno" kde hledáme
needle_img = cv.imread("cabbage.jpg", cv.IMREAD_UNCHANGED) # co hledáme v "senu"


result = cv.matchTemplate(haystack_img, needle_img, cv.TM_CCORR_NORMED) #matchtemplate porovná seno vs co hledáme a využijeme k tomu cv.TM_CCOEFF_NORMED / kouknou se na https://docs.opencv.org/4.11.0/ 4.11 / image processing a object detection

#cv.imshow("Result", result) # ukáže výsledek porovnáním templatem / debug window
#cv.waitKey()

min_val, max_val, min_loc, max_loc = cv.minMaxLoc(result) # vrátí nám minimální value (černý pixely a max bilé pixely + jejich lokace) 0 až 1


#best practice / po napsání print kódu 
threshold = 0.8
if max_val >= threshold:
    print("tresholdu odpovídá: ")
    needle_w = needle_img.shape[1] #vrací rozměry shody vodorovně / určeno [1]
    needle_h = needle_img.shape[0] # výška obrázku [0]
    top_left = max_loc # max loc = levý horní roh s nejlepší shodou / obsahuje souřadnice x a y odtum začneme kreslit obdelník
    bottom_right = (top_left[0] + needle_w, top_left[1] + needle_h) #Vezmeme levý horní roh (top_left) a přičteme šířku a výšku hledaného obrázku, abychom získali pravý dolní roh = bottom_right
    cv.rectangle(haystack_img, top_left, bottom_right,
             color=(255,0,0), thickness=1,lineType=cv.LINE_4) #vezmeme top left a bottom right a nareslíme v těchto souřadnicích  obdelník
    cv.imshow("Result", haystack_img)
    cv.waitKey()
    #pokud bychom chtěli export výsledku: JESTLI VYJDE ČAS
    #cv.imwrite("result.jpg", haystack_img)
else:
    print("nenašel jsem nic v rámci nastaveného tresholdu")






print("nejlepší je: %s" % str(max_loc)) #lokace
print("confidence: %s" % str(max_val)) #konfidence



#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------



