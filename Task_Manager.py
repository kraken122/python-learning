

def save_tasks(tasks):
    with open("tasks.txt" , "w", encoding="utf-8") as f:
        for task in tasks:
            f.write(task + "\n")

def load_tasks():
    tasks = []
    try:
        with open("tasks.txt", encoding="utf-8") as f:
            for line in f:
                tasks.append(line.strip())
    except FileNotFoundError:
        pass
    return tasks

def add_tasks():
    task = input("Сегодня мне надо сделать: ").strip(" ")
    while not task:
        print("Введите корректную задачу")
        task = input("Сегодня мне надо сделать: ").strip(" ")
    tasks.append(task)

def show_tasks():
    if not tasks:  
        print("На сегодня нет задач, урааа!")
    else:
        print("Вот ваши задачи на сегодня:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

def delete_task():
    try:
        number = int(input("Введите номер желаемой задачи:"))
    except ValueError:
        print("Ошибка ввода, введите число")
        return
    if 1 <= number <= len(tasks):
            tasks.pop(number - 1)
    else: print("Ошибка ввода, такого номера задачи нет")

tasks = load_tasks()

while True:
    print("1: Добавить задачу")
    print("2: Показать задачи")
    print("3: Удалить задачу")
    print("4: Выход")
    choice = input("Выберите пункт: ").strip()

    if choice == "1":
        add_tasks()
    elif choice == "2":
        show_tasks()
    elif choice == "3":
        delete_task()
    elif choice == "4":
        save_tasks(tasks)
        break
    else:
        print("Такого пункта нет, попробуйте снова.")
