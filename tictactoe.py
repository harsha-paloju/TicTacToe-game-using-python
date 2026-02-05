import numpy as np
import random
print()
print("----TIC TAC TOE----")
print()

def create_board():
    board=np.full((3,3),"-",dtype="str")
    return board
    
def user_move():
    row,col=input("keep Your Move - row column:").split(",")
    print()
    return [int(row)-1,int(col)-1]

def computer_move(a):
    il=random.choice(a)
    return il

def check_winner(b):
    if (b[0,0]=="X" and b[1,0]=="X" and b[2,0]=="X") or (b[2,0]=="X" and b[2,1]=="X" and b[2,2]=="X") or (b[2,2]=="X" and b[1,2]=="X" and b[0,2]=="X") or (b[0,2]=="X" and b[0,1]=="X" and b[0,0]=="X") or (b[0,0]=="X" and b[1,1]=="X" and b[2,2]=="X") or (b[0,2]=="X" and b[1,1]=="X" and b[2,0]=="X") or (b[0,1]=="X" and b[1,1]=="X" and b[2,1]=="X") or (b[1,0]=="X" and b[1,1]=="X" and b[1,2]=="X"):
        return 1
    elif (b[0,0]=="O" and b[1,0]=="O" and b[2,0]=="O") or (b[2,0]=="O" and b[2,1]=="O" and b[2,2]=="O") or (b[2,2]=="O" and b[1,2]=="O" and b[0,2]=="O") or (b[0,2]=="O" and b[0,1]=="O" and b[0,0]=="O") or (b[0,0]=="O" and b[1,1]=="O" and b[2,2]=="O") or (b[0,2]=="O" and b[1,1]=="O" and b[2,0]=="O") or (b[0,1]=="O" and b[1,1]=="O" and b[2,1]=="O") or (b[1,0]=="O" and b[1,1]=="O" and b[1,2]=="O"):
        return 0
    else:
        return -1




moves=0


a=[[0,0],[0,1],[0,2],[1,0],[1,1],[1,2],[2,0],[2,1],[2,2]]
ask=input("Do you want to start the game (Y/N):")

if ask=="y" or ask=="Y":
    b=create_board()
    print(b)
    print()
    while moves<5:
        
        
        
        if not(a):
            break
        ul=user_move()
        ur=ul[0]
        uc=ul[1]
        if [ur,uc] not in a:
            print("❌ This place is occupied try another place !!!---")
            print()
            ul=user_move()
            ur=ul[0]
            uc=ul[1]
        b[ur,uc]="X"
        
        a.remove([ur,uc])
        if check_winner(b)==1:
            print(b)
            print()
            print("********** Congratulations -- YOU WON 🏆 ***********")
            print()
            break
            
        
        
        cl=computer_move(a)
        cr=cl[0]
        cc=cl[1]
        
        if [cr,cc] not in a:
            while [cr,cc] not in a:
                cl=computer_move(a)
                cr=cl[0]
                cc=cl[1]
        elif not(a):
            print("****** GAME DRAWN ********")
            print()
            
                
                
        b[cr,cc]="O"
        a.remove([cr,cc])
        
    
        
        print(b)
        print()
        
        ans=check_winner(b)
        if ans==1:
            print(b)
            print()
            print("********** Congratulations -- YOU WON 🏆 ***********")
            print()
            break
        elif ans==0:
            print(b)
            print()
            print("********** SORRY YOU LOSE 🙂 ************")
            print()
            break
        
        moves+=1
    if check_winner(b)==-1:
        print("****** GAME DRAWN *****")
            
        print()    


elif ask=="n" or ask=="N":
    print()
    print("sare aadaku dengey")
    print()
    



            
        
        
        
    
        
        
            
        
        
        
        







