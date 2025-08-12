#def 1 python
#json pathlib
from pathlib import Path
import json

def user_service_create ():
    try:
        name_service = input("name service:    ".title())
        user_name = input("username:    ".title())
        password_service = input("service password:     ".title())
        password_service = int(password_service)
    
    except ValueError :
        pass
    except ZeroDivisionError:
        pass
    except TypeError:
        pass

    masir = Path(f"data/{name_service}.json")
    
    data_user = {}
    data_user["name service"] = name_service
    data_user["username"] = user_name
    data_user["password service"] = password_service
    
    a = json.dumps(data_user,sort_keys=True, indent=4) 
    x = masir.write_text(a)
       
    
