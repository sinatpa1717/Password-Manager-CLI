#remove

from pathlib import Path

def remove_list ():
    try:
        remove_list_input = input("remove file:    ".title())
        
    except FileNotFoundError :
        pass
    
    masir = Path(f"data/{remove_list_input}.json")
    masir.unlink()
    
    if masir:
        print("✅")
    else:
        print("error ❌".upper())
        
