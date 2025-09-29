nomataji = []

def jauns_nomatajs(v, uzv, pk, telnr, pazinojums):
    from main import Nomatajs

    for teksts in [v, uzv, pk, telnr]:
        if teksts == "":
            show_message(pazinojums, "Aizpildi visus laukus!")
            break
    else:
        nomataji.append(Nomatajs(v, uzv, pk, telnr))
        show_message(pazinojums, "Dati saglabāti!")
    
    print(nomataji)

def show_message(pazinojums, text):
    pazinojums["text"] = text