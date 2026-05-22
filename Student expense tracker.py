class Expense:
    def __init__(self,amount = 0, category = "None", discription = "None"):
        self._amount = amount
        self._category = category
        self._discription = discription

    def display(self):
        return f"Amount: {self._amount}, Category: {self._category}, Description: {self._discription}"
    def amount(self):
        return self._amount
    def category(self):
        return self._category

class Student:
    def __init__(self, name, id):
        self.name = name
        self.id = id
        self.expences = []
    
    def add_expence(self): #1
        try:
            amount = int(input("Enter ammount: "))
            category = input("Enter category: ")
            description = input("Enter description: ")

            expense = Expense(amount,category,description)
            self.expences.append(expense)

            print("-----------------------------") 
            print("Expence added successfully👍")
        except(ValueError):
            print("Please enter valid input for amount")

    def total_spent(self): #2
        total = 0

        for expence in self.expences:
            total += expence.amount()

        if not self.expences:
            print("-No expence inputed yet-")
        else:
            print(f"The total spent is {total}")
        
    def all_expences(self): #3
        print("Expences:")
        for expence in self.expences:
            print(expence.display())

        if not self.expences:
            print("-No expence inputed yet-")
        print("------------------------") 

    def category_total(self): #4
        total = 0

        category = input("Enter category: ").lower()

        for expence in self.expences:
            if category == expence.category().lower():
                total += expence.amount()
            else:
                continue
        
        if not self.expences:
            print("-No expence inputed yet-")
        elif category not in expence.category().lower():
            print(f"{category} wasn't found")
        else:
            print(f"The total for {category} is: {total}")
        print("------------------------------") 

def main():
    print("Student Expense Tracker")
    print("-----------------------")
    name = input("Enter your name: ")
    student_id = input("Enter your student id: ")

    student = Student(name, student_id)

    while True:
        try:
            print("""
______________________ 
1. Add Expense
2. View Total Spent
3. View All Expenses
4. View Category Total
5. Exit
______________________
                """)
            option = int(input("Enter option: "))

            match option:
                case 1:
                    student.add_expence()
                case 2:
                    student.total_spent()
                case 3:
                    student.all_expences()
                case 4:
                    student.category_total()
                case 5:
                    print("--Good bye--")
                    break
                case _:
                    print("Please enter valid input")

        except(ValueError):
            print("Please enter valid input")
        

main()