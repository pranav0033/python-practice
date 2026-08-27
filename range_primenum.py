l1 = [1,2,3,4,5,6,7,8,9,10,11]

for i in l1 :
    if i < 2:
        print(i , "Not a Prime")
    else:
        for j in range(2, i):
            if i % j == 0:
                break
                print(" The Number is Not Prime")
                
        else:
            print("The Number is Prime.")