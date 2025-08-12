# Store and manage passwords.
#programing sina
#python
#pathlib json 

import json
from pathlib import Path 
from def1 import user_service_create
from def2 import show_list
from def3 import user_search
from def4 import remove_list
class User :
    def __init__(self ,service , username , password):
        self.service = service 
        self.username = username
        self.password = password
        

class Password_input_user (User):
    def __init__(self, service, username, password):
        super().__init__(service, username, password)
        
        
    def show_input (self):
        massage = "-------Welcome to the command line------"
        print(massage.upper())
        
        flag = True
        while flag:
            massage1 = "Creating a new password for a service (1)"
            print(massage1.title())
            massage2 = "show list (2)"
            print(massage2.title())
            massage3 = "search service (3)"
            print(massage3.title())
            massage4 = "delet service (4)"
            print(massage4.title())
            massage5 = "esc (q)"
            print(massage5.title())
            
            try:
                input_usr = input("service:     ")
                print(input_usr.title())
            
            except ValueError:
                pass
            except TypeError:
                pass
            
            if input_usr == "1":
                masss = "--------welcome service create---------"
                print(masss.upper())
                user_service_create()
                
            elif input_usr == "2":
                masssx = "--------welcome show list---------"
                print(masssx.upper())
                show_list()
            elif input_usr == "3":
                xa = "--------welcome search list---------"
                print(xa.upper())
                user_search()
            elif input_usr == "4":
                xaty = "--------welcome remove list---------" 
                print(xaty.upper())               
                remove_list()
            elif input_usr == "q":
                flag = False
                
user = User(service="",password="",username="")
x = Password_input_user(service="" , password="" , username="")
x.show_input()