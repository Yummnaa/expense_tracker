"expense"
import json
from datetime import datetime
def add_expense(expenses):
   expense = {}
   category = input("Enter expense category: ")
   while True:
      try :
         amount = float(input("Enter expense amount: "))
         break
      except ValueError:
         print("please enter a valid number")
   while True:
      try:   
         date = input("Enter expense date (DD-MM-YYYY5): ")
         datetime.strptime(date,"%d-%m-%Y")
         break
      except ValueError:
         print("please enter a valid date")

   expense["category"] = category.lower()
   expense["amount"] = amount
   expense["date"] = date
   expenses.append(expense)
 
def total_expense(list_of_expenses):
   total = sum(item["amount"] for item in list_of_expenses)
   return total 

def save(expenses):

   with open("expenses.json","w")as file:
         
      json.dump(expenses,file,indent=4)

def display(expenses):
   if not expenses:
      print("no expenses yet")
   for expense in expenses:
      print(f"{expense['category']}|{expense['amount']}|{expense['date']}")

def category_total(expenses):
   totals={}
   for expense in expenses:
      category =expense["category"]
      amount=expense["amount"]
      totals[category]= totals.get(category,0)+ amount

   return totals
    

def load_expenses():
   try :
      with open("expenses.json","r") as file:
         expenses= json.load(file)
   except (FileNotFoundError,json.JSONDecodeError):
      expenses=[]
   return expenses
   
def main():
   list_of_expenses=load_expenses()
   
   while True:
      print("___MENU___")
      print("1.insert each expenses")
      print("2.calculate the total.")
      print("3.display the list")
      print("4.total by category")
      print("5.exit")
      need=input("select your choice(1,2,3,4,5): ")
      match need:
         case '1':
         
            add_expense(list_of_expenses)
            while True:
               choice=input("Do you want to add another expense? (yes/no): ")
               if choice.lower()=="no":
                  break
               if choice.lower()!="yes":
                  print("Invalid input. Please enter 'yes' or 'no'.")
                  continue
               add_expense(list_of_expenses)
            save(list_of_expenses)
            
         case '2':

            print(total_expense(list_of_expenses))
            
         case '3':
            display(list_of_expenses)
         case '4':
            if not list_of_expenses:
               print("no expenses yet")
            else:
               totals_list=category_total(list_of_expenses)
               for key,value in totals_list.items():
                  print(key,"|",value)
         case '5':
            print("exiting...")
            return
         case _:
            print("invalid option!..")
if __name__ == "__main__":
  main()
