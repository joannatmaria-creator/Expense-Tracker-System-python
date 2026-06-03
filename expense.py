class expense():
    def __init__(self):
        self.file="exp.txt"
    def add_expense(self):
        expense_id=input("enter expense id:")
        expense_category= input("enter expense category:")
        amount=input("enter amount:")
        try:
            with open(self.file,"r") as f:
                expenses=f.readlines()
        except:
            expenses=[]
        for expense in expenses:
            if expense.strip()=="":
                continue
            i,c,a=expense.strip().split(",")
            if i==expense_id:
                print("ALREADY ADDED")
                return
        with open(self.file,"a") as f:
            f.write(str(expense_id)+","+expense_category+","+str(amount)+"\n")
        print("EXPENSE ADDED")
    def view_expense(self):
        with open(self.file,"r") as f:
            expenses=f.readlines()
        if not expenses:
            print("NO EXPENSE CATEGORY TO VIEW")
            return
        print("EXPENSES LIST")
            
        for expense in expenses:
            if expense.strip()=="":
                continue
            i,c,a=expense.strip().split(",")
            print("\nexpense id:",i,
                  "\nexpense category:",c,
                  "\namount:",a,"\n")
    def search_expense(self):
        expense_id=input("enter expense id:")
        with open(self.file,"r") as f:
            expenses= f.readlines()
        found=False
        for expense in expenses:
            if expense.strip()=="":
                continue
            i,c,a=expense.strip().split(",")
            if i==expense_id:
                print("\nexpense id:",i,
                  "\nexpense category:",c,
                  "\namount:",a,"\n")
                found=True
        if not found:
            print("INVALID EXPENSE ID")
            return
    def update_expense(self):
        expense_id=input("enter expense id:")
        expenses_category= input("enter new expense category:")
        amounts=input("enter new amount:")
        
        with open(self.file,"r") as f:
            expenses=f.readlines()
        update=[]
        found=False
        for expense in expenses:
            if expense.strip()=="":
                continue
            i,c,a=expense.strip().split(",")
            if i==expense_id:
                update.append(str(i)+","+expenses_category+","+str(amounts)+"\n")
                found=True
            else:
                update.append(expense)
        with open(self.file,"w") as f:
            f.writelines(update)
        if found:
            print("EXPENSES UPDATED ")
        else:
            print("INVALID EXPENSE ID")
    def delete_expense(self):
        expense_id=input("enter expense id:")
        with open(self.file,"r") as f:
            expenses=f.readlines()
        delete=[]
        found=False
        for expense in expenses:
            if expense.strip()=="":
                continue
            i,c,a=expense.strip().split(",")
            if i==expense_id:
                found=True
            else:
                delete.append(expense)
        with open(self.file,"w") as f:
            f.writelines(delete)
        if found:
            print("EXPENSES DELETED")
        else:
            print("INVALID EXPENSE ID")
    def total_expense(self):
        with open(self.file,"r") as f:
            expenses=f.readlines()
        total=0
        for expense in expenses:
            if expense.strip()=="":
                continue
            i,c,a=expense.strip().split(",")
            total+=int(a)
        print("Total=",total)
system=expense()
while True:
    print("\nEXPENSE TRACKER")
    print("1.Add expense")
    print("2.View expense")
    print("3.Search expense")
    print("4.Update expense")
    print("5.Delete expense")
    print("6.Total expense")
    print("7.EXIT")
    choice=int(input("Enter your choice:"))
    if choice==1:
        system.add_expense()
    elif choice==2:
        system.view_expense()
    elif choice==3:
        system.search_expense()
    elif choice==4:
        system.update_expense()
    elif choice==5:
        system.delete_expense()
    elif choice==6:
        system.total_expense()
    elif choice==7:
        print("-----------------EXITING EXPENSE TRACKER----------------")
        break

    else:
        print("INVALID CHOICE")
            
        
            
        
        
            
        
            
            
        
