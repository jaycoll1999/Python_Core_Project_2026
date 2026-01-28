import os
os.system("color 30")  # 1 -> Blue, 4 -> Red text




i={1:"margerita",2:"farmhouse",3:"cheesbrust",4:"onionpizza"}
a={1:200,2:350,4:300}
print("-"*150)
print("\t\t\t\t\t\t\tDOMINOZZ PIZZA")
print("-"*150)

print(''' 
      1.Margerita
      2.farmhouse
      3.cheesbrust
      4.onionpizza
      
      ''')


pizza=[]
qyt=[]

while(True):
      x=int(input("enter the choice of your pizza:"))
      if x>4:
          print("enter valid number of pizza ")
          print(''' 
      1.Margerita
      2.farmhouse
      3.cheesbrust
      4.onionpizza
      
      ''')  
          continue
      y=int(input("enter the quantity for your choice:"))
      
      
      pizza.append(x)
      qyt.append(y)
      # print(pizza)
      # print(qyt)
      
    
                        
      ch=input("do you want to add more pizza(Y/N)")
      if ch=="n":
            print("-"*150)
            print('\t\t\t\t\tBILL')
            print("-"*150)
            print("|{:^16}  | {:^16}| {:^16}|  {:^16}|  {:^16}|".format("Sr.no","Name of Product","Quntity","Price","Total"))
            print("-"*150)
            s=1
            grandTotal=0
            
            for num in range(len(pizza)):
                  
                
      
                  print("|{:^16}  | {:^16}| {:^16}|  {:^16}|  {:^16}|".format(s,i[pizza[num]],qyt[num],a[pizza[num]],qyt[num]*a[pizza[num]]))
                  s=s+1
                  grandTotal=grandTotal+qyt[num]*a[pizza[num]]
                  print("-"*150)
                  print("\t\t\t\t\tyour total bill amount is ",grandTotal)