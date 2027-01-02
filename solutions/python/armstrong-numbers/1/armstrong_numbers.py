def is_armstrong_number(number):
    digits=len(str(number))
    res=0
    temp=number
    while(temp>0):
        rem=temp%10
        res=res + rem**digits
        temp=temp//10
    if number==res:
        return True
    return False
