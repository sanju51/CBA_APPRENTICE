import random

def randomm():
    s=random.randint(1,100)
    a=0
    ma=100
    
    print("i have a number in my mind between 1 to 100 guess it correctly in 7 attempts")
    
    while(a<ma):
        n=int(input("enter your guess"))
        a=a+1
        if(n>s):
            print("your guess is too high")
        elif(n<s):
            print("your guess is too low")
        else:
            print("congratulations you guessed it right")
            break
        
    if(a==max):
        print("you have exhausted your 7 attempts the number is",s)
    print("thank you for playing")
    
    
randomm()
    