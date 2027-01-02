def convert(number):
    n=''
    if number%3==0:
        n+='Pling'
    if number%5==0:
        n+='Plang'
    if number%7==0:
        n+='Plong'
    return n or str(number) 
    