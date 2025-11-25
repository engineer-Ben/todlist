def main():
    tasks = []

    while True:
        print("====TO-DO LIST====")
        print("1. Add task")
        print("2. Mark as done")
        print("3. Show tasks")
        print("4. Exit")
        user_input = int(input("Choose your option: "))

        if user_input == 1:
            tasks_number = int(input("Enter the number of tasks you want to add: "))

            for i in range(tasks_number):
                task = input("Add a task: ")
                tasks.append({"task": task, "done": False})
                print("Task is added")
        elif user_input == 2:
            for i,t in enumerate(tasks, 1):
                status = "✔" if t["done"] else "✖"
                print(f"{i}. [{status}] {t['task']}")
            mark_task = int(input("How many tasks do you want to mark as done: "))
            
            for i in range(mark_task):
                done_task = int(input("Enter the number of the task you want to mark as done: "))
                index=done_task - 1
                tasks[index]["done"] = True
                print(f"Task {tasks[index]['task']} marked as done!")

        elif user_input == 3:
               for i,t in enumerate(tasks, 1):
                status = "✔" if t["done"] else "✖"
                print(f"{i}. [{status}] {t['task']}")     

        elif user_input == 4:
            print("Goodbye!")
            break
            
main()
        
    