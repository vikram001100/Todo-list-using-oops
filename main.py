from classes import Task , choices
import csv




def main():
    
    tasks = []
    task_copy = tasks.copy()
    
    with open("todo.csv", mode="r", newline ="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            task = Task()
            task.name = row["name"]
            task.type = row["type"]
            task.status= row["status"]
            tasks.append(task)
            


    
 
    
    while True:
        try:
            user = choices()
        
        
        
        #Taking the user input

        
            # Breaking the loop and saving in csv
            if user == "3":
                # save in csv
                break
            
            
            # option 2 is for adding tasks
            elif user == "1":
                new = Task() # first we tell compiler new is a variable of type task
                new.add()    # then our compiler knows that new is a varible of type task so it will store several 
                tasks.append(new)             # and also it can access all the methods we have defined for the class task               
                
                
                
            # this is for viewing the tasks    
            elif user == "2":
                type = input("Do you want to view daily tasks or weekly")
                
                for task in tasks:
                    
                    if type == "daily" and task.type=="daily" and task.status == "False":
                        task.print_info()
                        stat = (input("Do you want to mark this as complete")).strip().lower()
                        if stat =="y":
                            task.mark_as_completed()
                        else:
                            pass
                        
                            
                            
                        
                    elif type == "weekly" and task.type == "weekly":
                        task.print_info()
                        stat = (input("Do you want to mark this as complete")).strip().lower()
                        if stat =="y":
                            task.mark_as_completed()
                        else:
                            pass
                
            else:
                print("Please choose from the given options")
                
                # Now we upadate in list so that it doesnt cause indexing error while running
        except:
            print("Invallid Choice")      
            
             
        for item in task_copy:
            if task.status == "True":
                tasks.remove(item)
                   

            
    with open("todo.csv", mode = "w", newline ="") as file:
        fieldnames = ["name","type","status"] 
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for task in tasks:
            writer.writerow({"name":task.name, "type":task.type,"status":task.status}) 
    
if __name__ == "__main__":
    main()