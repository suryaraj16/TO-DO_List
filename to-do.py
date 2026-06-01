tasks = []

while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        task = input("Enter Task: ")
        tasks.append(task)
        print("Task Added!")

    elif choice == "2":
        print("\nTasks:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

    elif choice == "3":
        num = int(input("Enter Task Number: "))
        if 1 <= num <= len(tasks):
            tasks.pop(num - 1)
            print("Task Deleted!")
        else:
            print("Invalid Task Number")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid Choice")