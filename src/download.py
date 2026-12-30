import requests
import sys 
from pathlib import Path

DATE= sys.argv[1]

URL = "https://registers.esma.europa.eu/solr/esma_registers_firds_files/select"

params = {
    "q": "*",
    "fq": f"publication_date:[{DATE}T00:00:00Z TO {DATE}T23:59:59Z]",
    "rows": 100,
    "wt": "json",
}
ROOT= Path("data/raw")
ROOT.mkdir(parents=True,exist_ok=True)

try: 
    response=requests.get(URL,params=params,timeout=30)
    response.raise_for_status()
except requests.RequestException as e :
    print(f"ESMA request failed: {e}")
    sys.exit(1)

data=response.json()

found=0
for element in data["response"]["docs"]:

    file_name=element["file_name"]

    if file_name.startswith("FULINS_E"):
        found+=1
        path=ROOT / file_name

        if path.exists():
            print(f" file : {file_name} : already there")
        else:
            try:
                writing=requests.get(element["download_link"],timeout=60)
                writing.raise_for_status()

                path.write_bytes(writing.content)

                print("downloaded,",file_name)

            except requests.RequestException as e :


                print(f" Error when writing the file {file_name} : {e}")
                sys.exit(1)

               
if not found : 
    print("NO FILES FOUND FOR THIS DATE ")
    sys.exit(1)
            

