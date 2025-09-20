def add_tasks(tasks, description, priority):
    tasks.append({'description': description, 'priority': priority})
def list_tasks(tasks):
    for task in tasks:
        print(f'Desription: {task["description"]}, Priority: {task["priority"]}')
def total_no_of_tasks(tasks):
    return len(tasks)
def filter_by_priority(tasks, priority):
    return filter(lambda task: task['priority'] == priority, tasks)

def task_manager():
    tasks = []
    while True:
        print('\n Task manager')
        print('1. Add a task')
        print('2. List all taks')
        print('3. Show total number of tasks')
        print('4. Filter tasks by priority')
        print('5. Exit program')

        choice = input('Enter your choice: ')
        if choice == '1':
            description = input('Enter a word to describe your task: ')
            priority = input('Enter task priority: ')
            add_tasks(tasks, description, priority)
        elif choice == '2':
            list_tasks(tasks)
        elif choice == '3':
            print(f'You have {total_no_of_tasks(tasks)} tasks')
        elif choice == '4':
            priority = input('Enter priority to be filtered by: ')
            print(f'Tasks under {priority} priority:')
            tasks_by_priority = filter_by_priority(tasks, priority)
            list_tasks(tasks_by_priority)
        elif choice == '5':
            break

task_manager()