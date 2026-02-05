status = int(input("status kirit: "))

match status:
    case 200:
        print("Ok")
    case 404:
        print("Not found")
    case 500:
        print("server error")
    case 403:
        print("forbidden")
    case _:
        print("Nimadir xato")


shakl = input("Shakl kirit: ").lower()

match shakl:
    case "uchburchak":
        t = int(input("tomoni kirit: "))
        asos = int(input("Asos kirit: "))
        print(f"Yuzi: {t*asos / 2}")
    case "tortburchak":
        eni = int(input("eni kirit: "))
        boyi = int(input("boyi kirit: "))
        print(f"Yuzi: {eni * boyi}")
    case _:
        print("Xato shakl kiritdz")
