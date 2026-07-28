import csv
import os

FILENAME = "tasks.csv"

class Task():
    def __init__(self, Performer, Discription, id, priority = 1):
        self.id = id
        self.Performer = Performer
        self.Discription = Discription
        self.priority = priority

    def __str__(self):
        return (
            f"Performer Name: {self.Performer}\n"
            f"ID: {self.id}\n"
            f"Discription: {self.Discription}\n"
            f"priority: {self.priority}"
        )
    
    
    def __repr__(self):
        return self.__str__()

class Task_List():
    def __init__(self):
        self.filename = FILENAME
        self.tasklist = self.setup()
        
    def set_header(self):
        header = ["Performer", "Discription", "id", "priority"]
        with open(self.filename, mode='w', encoding="utf-8", newline='') as file:
            writer = csv.writer(file)
            writer.writerow(header)

    def setup(self):
        file_exist = os.path.isfile(self.filename) and os.path.getsize(self.filename) > 0
        if file_exist:
            return self.load_from_file()
        self.set_header()
        return []

    def add_task(self, task):
        if self.is_exist(task):
            return False
        self.tasklist = self.tasklist + [task]
        self.tasklist = self.sort_by_priority()
        self.rewrite_file()
        return True

    def is_exist(self, task):
        for i in self.tasklist:
            if i.id == task.id:
                return True
        return False

    def search_by_id(self, id):
        for i in self.tasklist:
            if i.id == id:
                return i
        return None

    def sort_by_priority(self):
        return sorted(self.tasklist, key = lambda t: t.priority, reverse=True)
    
    def remove(self, id):
        res = self.search_by_id(id)
        if res:
            self.tasklist = [t for t in self.tasklist if t.id != id]
            self.rewrite_file()
            return True
        return False

    def load_from_file(self):
        with open(self.filename, mode='r', encoding='utf-8', newline='') as file:
            reader = csv.reader(file)
            next(reader, None)
            task_list = []
            for row in reader:
                if not row or len(row) < 4:
                    continue
                p, d, id, pr = row
                task = Task(p, d, id, int(pr))
                task_list = task_list + [task]
            return task_list

    def save_to_file(self,task):
        data = [task.Performer, task.Discription, task.id, task.priority]
        with open(self.filename, mode='a', encoding='utf-8', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(data)

    def rewrite_file(self):
        self.set_header()
        for i in self.tasklist:
            self.save_to_file(i)

def new_task():
    Performer = input("Performer name:: ").strip()
    Discription = input("Discription:").strip()
    id = input("performer id: ").strip()
    while True:
        try:
            priority = int(input("priority (1 low, 2 medium, 3 high): ").strip())
        except ValueError:
            print("invalid priority. must be (1, 2, 3)")
            continue
        if 1 <= priority <= 3:
            return Task(Performer, Discription, id, priority)
        print("invalid priority(1, 2, 3)")
        
        
    

    # if raw_priority.isdigit() and (1 <= raw_priority <= 3):
    #     priority = raw_priority
    #     return Task(Performer, Discription, id, priority)
    # print("invalid priority!!")
    # return None
    
# def check_priority(task):
#     if task.priority.isdigit() and (1 <= task.priority <= 3):
#         return True
#     return False

def get_id():
    id = input("enter task id to search: ").strip()
    return id

def run_add(manager):
    task = new_task()
    if manager.add_task(task):
        print("task added.")
        return True
    print("this id is already exist")
    return False

def run_search(manager):
        id = get_id()
        res = manager.search_by_id(id)
        print(res if res else "task not found!!")

def run_dispaly(manager):
        for i in manager.tasklist:
            print(i)

def run_remove(manager):
    id = get_id()
    if manager.remove(id):
        print("task were removed")
    else:
        print("task not found")



    
def main():
    manager = Task_List()
    print("============== WELCOME ==============")
    while (True):
        print("1. add Task")
        print("2. search task")
        print("3. show tasks")
        print("4. remove task")
        print("5. exit")
        raw_choice = input("enter your choice: ")
        if not raw_choice.isdigit():
            print("please Enter a number!")
            continue

        choice = int(raw_choice)

        match choice:
            case 1:
                run_add(manager)
            case 2:
                run_search(manager)
            case 3:
                run_dispaly(manager)
            case 4:
                run_remove(manager)
            case 5:
                break
            case _:
                print("invalid choice!! try again")


if __name__ == "__main__":
    main()
