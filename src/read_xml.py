import zipfile 

import xml.etree.ElementTree as ET

import csv

FILES = [
    "data/raw/FULINS_E_20261219_01of02.zip",
    "data/raw/FULINS_E_20261219_02of02.zip",
]
NS="{urn:iso:std:iso:20022:tech:xsd:auth.017.001.02}"



with open("data/clean/instruments.csv","w",newline="",encoding="utf-8") as out :

    writer=csv.writer(out)
    writer.writerow(["isin", "full_name", "currency", "cfi", "mic", "first_day", "last_day"])
    count=0

    for file in FILES:
        with zipfile.ZipFile(file) as archive:
            name_xml=archive.namelist()[0]
            with archive.open(name_xml) as f:

                for event,balise in ET.iterparse(f):

                    if balise.tag== NS + "RefData":
                    
                        first_bloc=balise.find(NS + "FinInstrmGnlAttrbts")
        
                        isin= first_bloc.findtext(NS+ "Id") # isin
        
                        fullnm=first_bloc.findtext(NS+ "FullNm") # full name
        
                        currency=first_bloc.findtext(NS+"NtnlCcy") # the currency 
        
                        cfi=first_bloc.findtext(NS+"ClssfctnTp") # classification of financial instruments 
        
        
                        second_bloc=balise.find(NS+"TradgVnRltdAttrbts")
        
                        mic = second_bloc.findtext(NS+"Id")  # market identifier code 
        
                        first_day=second_bloc.findtext(NS+"FrstTradDt") # first_day_trade
        
                        last_day=second_bloc.findtext(NS+"TermntnDt")
        
                        writer.writerow([isin,fullnm,currency,cfi,mic,first_day,last_day])
        
                        count+=1
                        
                        balise.clear()
                print(count)




