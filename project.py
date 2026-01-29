''' 1 for snake
    0 for gun         (ye input krne ke liye okkk)
   -1 for water'''




import random
computer=random.choice([-1,0,-1]) 

youstr=input("enter you choice :")   

youdict={"s":1,"g":0,"w":-1}   
compdict={1:"snake",0:"gun",-1:"water"}   
you=youdict[youstr]

print("your choice",compdict[you])      
print("cumputer choice",compdict[computer])

if(computer==you):        
    print("its a draw")

else:                        

    if(computer==-1 and you==1):
        print("you win")
    elif(computer==1 and you==-1):      
        print("you lose")                
    elif(computer==0 and you==1):
        print("you lose")
    elif(computer==1 and you==0):
        print("you win")
    elif(computer==-1 and you==0):
        print("you lose")
    elif(computer==0 and you==-1):
        print("you win")


    else:
        print("something went wrong")  
            
                 
  
