def process(a):

    count=0
    while a>0:
        count=count+1
        a=a//10
    return count

print(process(56789))


