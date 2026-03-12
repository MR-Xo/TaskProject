from .task import Task  # Assuming you renamed Task.py to task.py
from datetime import date
from tabulate import tabulate
from argparse import Namespace

class TaskController:
    def __init__(self,file_name):
        self.file_name=file_name
        
        
    def add_task(self,args):
        """Adds a new task to the storage file."""
        #1 Set default start date if not provided
        if not args.start_date:
            args.start_date = date.today().isoformat()
        
        #2 Task object 
        task = Task(args.title, args.description, args.start_date, args.end_date, args.done)
        #order is very important here because you pass the values as "positional arguments"
        # Python associates the first value with the first variable in the __init__ of the Task.py file
        
        #3 open file and save file
        with open(self.file_name, 'a') as file:
            file.write(str(task) + '\n')
        
        
    def list_task(self):
        all_tasks = self.list_all_tasks()
        return [t for t in all_tasks if not t['done']]
        
    
    def list_all_tasks(self):
        #Reads the file and returns a list of dictionaries for all tasks.
        tasks = []
        try:
            with open(self.file_name, 'r') as file:
                for line in file:
                    # .strip() removes the newline character '\n' from the end of the line
                    parts = line.strip().split(',')
                    if len(parts) < 5: continue
                    title, description, start_date, end_date, done = parts 
                    tasks.append({
                        'title': title,
                        'description': description,
                        'start_date': start_date,
                        'end_date': None if end_date == "None" else end_date,
                        'done': done == 'True'
                    })
        except FileNotFoundError:
            return [] # If the file doesn't exist, return an empty list
        return tasks
        
        
    def dut_date(self,start,end):
        # Check if end date exists before parsing
        if not end or end == "None" or end == "N/A":
            return "N/A"
        
        #Calculates days remaining using date objects.
        dut_delta= (date.fromisoformat(end) - date.fromisoformat(start)).days
        return f'{dut_delta} days left.'
    
    
    def print_table(self, tasks):
        #Formats and prints tasks using the tabulate library.
        formatted_tasks = []
        for number, task in enumerate(tasks, start=1):
            due = self.dut_date(task['start_date'], task['end_date'] if  task['end_date'] else 'N/A')
            formatted_tasks.append({'no.':number , **task, 'Due':due})
        
        print(tabulate(formatted_tasks, headers = 'keys', tablefmt='grid'))

        
    def display(self,args):
        #Main entry for the 'list' command.
        tasks = self.list_all_tasks() if args.all else self.list_task()
        if not tasks:
            print("No tasks found!")
            return 
        self.print_table(tasks)
    
    
    def check_task(self,args):
        #Marks a specific task as done.
        index= args.task 
        tasks_list = self.list_all_tasks()
        if not index or index <=0 or index > len(tasks_list):
            print(f'Error: Task number {index} is invalid.')
            return 
        
        tasks_list [index - 1] ['done'] = True # Mark the task as done
        self._rewrite_tasks(tasks_list)
        print(f"Task #{index} marked as done.")
        

    def remove(self, args):
        #Removes a task from the list.
        tasks= self.list_all_tasks()
        index = args.task if args.task else len(tasks) # Use the correct argument name
        
        if not tasks or index  <= 0 or index > len(tasks):
            print(f"Error: Task #{index} doesn't exist! or No tasks to remove.")
            return 
        #now we are sure that the index is valid
        tasks.pop(index-1) #index-1 because of 0-based indexing
        self._rewrite_tasks(tasks) #Rewrite the file with the updated list after removal
        print(f"Task #{index} removed.")
        
    def reset(self,args):
        #Clears all tasks from the storage file.
        with open (self.file_name, 'w') as file:
            file.write('')
        print("All tasks have been reset.")
            
            
    def _rewrite_tasks(self, tasks):
    # Clear the file content first
        open(self.file_name, 'w').close()
        for t in tasks:
            # Re-add each task from the list
            self.add_task(Namespace(**t))
