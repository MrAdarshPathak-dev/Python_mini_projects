task = []
completed_task = []
# to add task---->
def add_task():
    work = input("Enter task: ")
    task.append(work)
    print(f"'{work}' Added ")


# to delete/remove any task---->
def delete_task():
        work = input("Enter task to delete: ")
        if work not in task:
            print("Task not found")
        else:
            task.remove(work)
            print(f"'{work}' DELETED! ")



# to update any task---->
def update_task():
    work = input("Enter which task to Update: ")
    if work not in task:
        print("Task not found")
    else:
        updated_work = input("Enter what to update: ")
        task.remove(work)       
        task.append(updated_work)
        print(f"'{work}' Updated to '{updated_work}' ")

#  mark task as completed task (append to completed task list.)
def mark_completed():
    
    completed_work = input("Enter completed task: ")
    if completed_work not in task:
        print("Task not found!")
    else:
        completed_task.append(completed_work)
        task.remove(completed_work)
        print(f"'{completed_work}' COMPLETED ✔ ")


# to show all tasks---->
def show_pending_tasks():
    return task

def show_completed_tasks():
    return completed_task


while True:
    # menu-->
    print("\n----------- TASK MANAGER-----------")
    print("1.Add Task")
    print("2.Remove Task")
    print("3.Update Task")
    print("4.Mark Completed")
    print("5.View Pending Tasks List")
    print("6.View Completed Tasks List")
    print("7.Exit")

    # user input
    choice = input("Enter your choice: ")

    # add task
    if choice == "1":
        add_task()

    # remove task
    elif choice == "2":
        delete_task()

    # update task
    elif choice == "3":
        update_task()

    # mark completed task
    elif choice == "4":
        mark_completed()

    # view pending task list.
    elif choice == "5":
        if not task:
            print("Empty Task List!")
        else:
            all_tasks = show_pending_tasks()
            for tsk in all_tasks:
                print(tsk)

    # show completed tasks list
    elif choice == "6":
        completed = show_completed_tasks()
        for tsk in completed:
            print(f"{tsk} ✔")

    # exit 
    elif choice == "7":
        print("Exited")
        break

    # otherwise
    else:
        print("Choose valid option!!!")
        






