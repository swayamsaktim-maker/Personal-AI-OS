print("-"*10, "TO DO LIST" , "-"*10)
tasks = []

def add_task():
    task = {
        "task name": input("enter your task:"),
        "start time": float(input("enter task starting time:")),
        "completed":False
    }
    tasks.append(task)
    print("task added successfully")
    print("current tasks are:",tasks)

def delete_task():
    delete = input("enter task name:")
    for task in tasks:
        if task["task name"] == delete:
            tasks.remove(task)
            print("task deleted successfully")
            print("current tasks are:",tasks)

def view_task():
    for task in tasks:
        print(f"task:{task['task name']}")
        print(f"start time:{task['start time']}")
        print(f"done:{task['completed']}")

def mark_completed():
    name = input("enter task name:")
    for task in tasks:
        if task["task name"] == name:
            task["completed"]= True

while True:
    print("1.add task")
    print("2.delete task")
    print("3.view task")
    print("4.mark completed")

    choice = int(input("enter your choice:"))

    if choice == 1:
        add_task()

    elif choice == 2:
        delete_task()

    elif choice == 3:
        view_task()

    elif choice == 4:
        mark_completed()

    else:
        break