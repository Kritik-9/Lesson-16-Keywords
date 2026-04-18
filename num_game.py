for x in range(10):
    if x % 20 == 0:
        print("buzz",x)
    elif x % 5 == 0:
        pass
    elif x % 3 == 0:
        print("twist",x)
    else:
        print(x)