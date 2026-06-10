# To Do List Application

tasks = []


def add_task():

    task_name = input("Enter your task: ")

    task = {
        "description": task_name,
        "completed": False
    }

    tasks.append(task)

    print("Task Added Successfully!")


def view_tasks():

    if len(tasks)==0:
        print("No tasks available")

    else:

        for index, task in enumerate(tasks):

            status = "Completed" if task["completed"] else "Pending"

            print(
            index+1,
            task["description"],
            "-",
            status
            )


def complete_task():

    view_tasks()

    number=int(input("Enter task number completed: "))

    tasks[number-1]["completed"]=True

    print("Great! Task Completed")


while True:

    print("\n------ TO DO LIST ------")
    print("1. Add Task")
    print("2. View Task")
    print("3. Complete Task")
    print("4. Exit")


    choice=input("Choose option: ")


    if choice=="1":
        add_task()

    elif choice=="2":
        view_tasks()

    elif choice=="3":
        complete_task()

    elif choice=="4":
        print("Thank You")
        break

    else:
        print("Wrong Choice")
