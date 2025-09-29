nomataji = []

def jauns_nomatajs(v, uzv, pk, telnr, pazinojums):
    from main import Nomatajs

    for teksts in [v, uzv, pk, telnr]:
        if teksts == "":
            show_message(pazinojums)
            break
    else:
        print(1)
        nomataji.append(Nomatajs(v, uzv, pk, telnr))
    
    print(nomataji)

def show_message(pazinojums):
    pazinojums["text"] = "Aizpildi visus laukus!"