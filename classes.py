# task for next two days is to create a todo list
# that store two types of tasks daily and weekly
# daily tasks are shown to you every day and reset every day
# weekly tasks are shown until you mark them as done
# you can add tasks daily or weekly
# there are some tasks already icluded in the daily lists and will be included forever 
# first crete this on python then later we can move it to a web app or mobile app


from enum import Enum
# Still bit confused about enum's usage!!!!

class TaskType(Enum): 
    daily = "daily"
    weekly = "weekly"




class Task:

    
    def __init__(self, name="", type=TaskType):
        self.name = name
        self.type = type
        self.status = "False"

        
    def add(self):  
        self.name = input("Enter task name: ").strip()
        aloo = input("Enter task type (daily/weekly): ").strip()
        
        if input not in ["daily","weekly"]:
            raise ValueError("Invalid input")
        
        elif aloo == "daily":
            self.type = TaskType.daily.value
        elif aloo == "weekly":
            self.type = TaskType.weekly.value
        else:
            pass

        
        # make type in a way that it accepts only two vlauues daily or weekly using enum
    
    def mark_as_completed(self):
        self.status = "True"

    def print_info(self):
        print(f"{self.name}\n{self.status}")
        
        
class CompletedTask(Task):
    status = "True"
    def __init__(self, name="", type=TaskType,status=status):
        super().__init__(self, name="", type=TaskType,status=status)


    
              
        
def choices():
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Exit")
    choice = input("Enter your choice: ")
    return choice    
       
    
