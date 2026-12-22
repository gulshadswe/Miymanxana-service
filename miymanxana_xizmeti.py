
xana_túrleri = ["Apiwayi", "Lyuks", "Prezident"]

bahalar = [35, 70, 140]

balans = 400  # Dollarda
menyu = ["Xanalar", "Bronlaw", "Shigiw"]


def xanalardi_kórsetiw():
    print("--- XANALAR ---")
    for i in range(len(xana_túrleri)):
        print(f"{xana_túrleri[i]} - ${bahalar[i]}")


def baha_esaplaw(xana):
    try:
        keshe = int(input("Neshe keshe qalasiz: "))
    except ValueError:
        print("Tek san kirgiziń!")
        return 0

    if keshe <= 0:
        print("0 den úlken san kirgiziń!")
        return 0

    index = xana_túrleri.index(xana)
    return bahalar[index] * keshe


def bronlaw():
    global balans

    xana = input("Xana túri: ")
    if xana not in xana_túrleri:
        print("Bunday xana joq")
        return

    uliwma_baha = baha_esaplaw(xana)
    if uliwma_baha == 0:
        return

    print(f"Uliwma baha: ${uliwma_baha}")
    if balans >= uliwma_baha:
        balans -= uliwma_baha
        print(f"Xana bronlandi! Qalǵan balans: ${balans}")
    else:
        print("Aqsha jetpeydi")


def miymanxana():
    while True:
        print()
        for i in range(len(menyu)):
            print(f"{i + 1}. {menyu[i]}")

        tańlaw = input("Tańlań (1-3): ")

        if tańlaw == "1":
            xanalardi_kórsetiw()
        elif tańlaw == "2":
            bronlaw()
        elif tańlaw == "3":
            print("Saw bolin!")
            break


miymanxana()
