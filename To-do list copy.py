
tasks = []

def add_task():
    task = input('Enter a task: ')
    tasks.append(task)
    print(f"Task '{task}' added!")

def view_task():
      if tasks:  
            print('Tasks: ')
            for i, tasks in enumerate(tasks, start=1):
                print(f'{i}. {tasks}')
            else:
                print("No task availble")

def delete_task():
    task_number = int(input('Enter the number to delete: '))
    del tasks[task_number]
    print(f'Task {task_number} deleted')

def main():
    while True:
        print('Options')
        print('1.   Add Task')
        print('2.   View Tasks')
        print('3.   Delete Task')
        print('4.   Quit')

        choice = input('Choose an option: ')

        if choice == '1':
            add_task()
        elif choice == '2':
            view_task()
        elif choice == '3':
            delete_task()
        elif choice == '4':
            break
        else:
            print('invalid option!')

if __name__ == "__main__":
    main()
    