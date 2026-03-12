from argparse import ArgumentParser
# Note: Using '.' in 'from .TaskController' implies this is part of a package.
from .task_controller import TaskController
def main():
    # Initialize the controller with the storage file 'TaskFile.txt'
    controller = TaskController('TaskFile.txt') 
    
    # Create the main parser for the application
    parser= ArgumentParser(description='Task Manager Application')
    # Create subparsers to handle different commands (add, list, check, etc.)
    subparsers = parser.add_subparsers()
    
    # --- ADD COMMAND ---
    add_task = subparsers.add_parser('add', help='Add a new task')
    add_task.add_argument('title', help='Title of the task', type=str)
    add_task.add_argument('-d', '--description', help='Description of the task', type=str, default="No Description")
    add_task.add_argument('-s', '--start_date', help='Start date (YYYY-MM-DD)', type=str, default=None)
    add_task.add_argument('-e', '--end_date', help='End date (YYYY-MM-DD)', type=str, default=None)
    add_task.add_argument('--done', help='Check if task is done', action='store_true') 
    
    add_task.set_defaults(func=controller.add_task)
    #func variable You can name it any name you want
    
    # --- LIST COMMAND ---
    list_task = subparsers.add_parser('list', help='list all tasks')
    list_task.add_argument('-a','--all', help='list all tasks', action= 'store_true')
    # action='store_true' means if the flag exists, it becomes True. If not, it's False.
    
    list_task.set_defaults(func=controller.display)
    
    # --- CHECK COMMAND --- 
    check_task = subparsers.add_parser('check', help='Check a task as done')
    check_task.add_argument('-t', '--task', help='number', type=int ,default=None)
    
    check_task.set_defaults(func=controller.check_task)
    
    # --- REMOVE COMMAND ---
    remove_task = subparsers.add_parser('remove',help='remove a task')
    remove_task.add_argument('-t','--task', help='Task number to remove', type=int, default=None)
    
    remove_task.set_defaults(func=controller.remove)
    
    # --- RESET COMMAND ---
    reset = subparsers.add_parser('reset', help='reset/Clear all tasks')
    
    reset.set_defaults(func=controller.reset)
    
    # Parse the arguments from the command line
    args = parser.parse_args() ###
    
    
    # Check if a function was assigned to the command, then execute it
    # We pass 'args' so the function can access title, description, etc.
    if hasattr(args, 'func'):  
        args.func(args)
    else:
        parser.print_help() # Show help if no command is provided


if __name__ == "__main__":
    main()