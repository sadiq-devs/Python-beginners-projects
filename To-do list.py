
tasks = []

while True:
    print('Options')
    print('1.   Add Task')
    print('2.   View Tasks')
    print('3.   Delete Task')
    print('4.   Quit')

    choice = input('Choose an option: ')

    if choice == '1':
        task = input('Enter a task: ')
        tasks.append(task)
        print(f"Task '{task}' added!")
    elif choice == '2':
        if tasks:  
            print('Tasks: ')
            for task, in tasks:
                print(f'{tasks}')
        else:
            print('No task available')
    elif choice == '3':
        task_number = int(input('Enter the number to delete: '))
        del tasks[task_number]
        print(f'Task {task_number} deleted')
    elif choice == '4':
        break
    else:
        print('invalid option!')
    