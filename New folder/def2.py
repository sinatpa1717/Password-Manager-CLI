#def 1 python
#json pathlib
from pathlib import Path 
def show_list ():
    masir = Path("data")
    for i in masir.glob("*.json"):
        print(i.name)
    
