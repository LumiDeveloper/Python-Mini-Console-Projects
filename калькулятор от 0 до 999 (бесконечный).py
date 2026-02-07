while (True):
    x = int(input())
    y = int(input())

    if x >= 999 or y >= 999:
        print ("Число x или y слишком большое")
        break
    if x <= 0 or y <= 0:
        print ("Число x или y слишком маленькое")
        break
    else:
        print (x * y)