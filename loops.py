for i in range (2 , 101):
    isdivide = False

    for j in range (2,i//2+1):
         if i%j == 0:
              isdivide = True

    if isdivide == False:
        print(i)          


    


