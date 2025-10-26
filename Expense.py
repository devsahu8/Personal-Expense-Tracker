import datetime
import calendar
from expenseclass import Expense
def main():
    print("Expense Tracker Start Hone de....✅")
    expense_file_path="expense_file.csv"
    budget=1000
    expense_class=get_details()
    save_details(expense_class,expense_file_path)
    summ_details(expense_file_path,budget)

def get_details():
    expense_name=input("Kaha kharcha kiya:")
    amount=float(input("Kitne ka(₹):"))
    categories=["🌮Food","💼Work","🏠Home","🥳Fun","🌟Misc"]
    while True:
        print("Ek Category choose kr:")
        j=1
        for i in categories:
            
            print(f"Enter {j} for {i}")
            j=j+1
        m=int(input(f"Choose from 1-{len(categories)}:"))-1
        if -1<m<5:
            new_expenseclass=Expense(name=expense_name,category=categories[m],amount=amount)
            return new_expenseclass
        else:
            print("Shana mt bn ek number choose kr.")
    
def save_details(expense_class , expense_file_path):
    with open(expense_file_path,'a' , encoding='utf-8') as file:
        file.write(f"{expense_class.name},{expense_class.category},{expense_class.amount}\n")

def summ_details(expense_file_path,budget):
    expense_readed=[]
    with open(expense_file_path,encoding='utf-8') as file:

        for line in file.readlines():
            name,category,amount=line.rstrip().split(",")
            line_expense=Expense(name=name,amount=float(amount),category=category)
            expense_readed.append(line_expense)
    amount_by_category={}
    for expense in expense_readed:
        key=expense.category
        if key in amount_by_category:
            amount_by_category[key]+=expense.amount
        else:
            amount_by_category[key]=expense.amount
    print("◻️ Summary:kha kha karcha h tera")
    for key,amount in amount_by_category.items():
        print(f"{key}:₹{amount}")
    total_spent=sum([expense.amount for expense in expense_readed])
    print(f"☢️ Total kharca ₹{total_spent}")
    budget_left=budget - total_spent
    print(f"₹{budget_left} bache h 😌.")
    budeget_day=budget_left/days_left_in_month()
    if budget_left>0:
        print(f"🙌 You can spend ₹{budeget_day:.2f} in this month everyday.")
    else:
        print("Bhai mt kr aur kharcha, khtam tere paise😭")

def days_left_in_month():
    today = datetime.date.today()
    total_days = calendar.monthrange(today.year, today.month)[1]
    days_left = total_days - today.day
    return days_left

if __name__=="__main__":

    main()
