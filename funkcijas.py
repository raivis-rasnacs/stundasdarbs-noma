nomataji = []

from main_ui import pazinojums

def jauns_nomatajs(v, uzv, pk, telnr):
    from main import Nomatajs

    if v != "":
        if uzv != "":
            if pk != "":
                if telnr != "":
                    nomataji.append(Nomatajs(v, uzv, pk, telnr))
                else:
                    pazinojums["text"] = "Ievadi tel. nr.!"
            else:
                ...
        else:
            ...
    else:
        ...
    
    print(nomataji)