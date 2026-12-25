import zipfile 

import xml.etree.ElementTree as ET

FILE="data/raw/FULINS_E_20261219_01of02.zip"
NS="{urn:iso:std:iso:20022:tech:xsd:auth.017.001.02}"

with zipfile.ZipFile(FILE) as archive:

    name_xml=archive.namelist()[0]

    with archive.open(name_xml) as f:

        for event, balise in ET.iterparse(f):

            if balise.tag== NS + "RefData":

                first_bloc=balise.find(NS + "FinInstrmGnlAttrbts")

                isin= first_bloc.find(NS+ "Id").text # isin

                fullnm=first_bloc.find(NS+ "FullNm").text # full name

                currency=first_bloc.find(NS+"NtnlCcy").text # the currency 

                cfi=first_bloc.find(NS+"ClssfctnTp").text # classification of financial instruments 


                second_bloc=balise.find(NS+"TradgVnRltdAttrbts")

                mic = second_bloc.find(NS+"Id").text  # market identifier code 

                first_day=second_bloc.find(NS+"FrstTradDt").text # first_day_trade
                
                print(isin, fullnm, currency, cfi, mic, first_day)

                break




