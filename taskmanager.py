import pandas as pd

FILE_NAME = "tasks.csv"

try:
    tasks_df = pd.read_csv(FILE_NAME)
except:
    # create empty dataframe if file not exists
    tasks_df = pd.DataFrame(columns=["description", "priority"])


def save_tasks():
    tasks_df.to_csv(FILE_NAME, index=False)


def list_tasks():
    if tasks_df.empty:
        print("\nNo tasks available.")
    else:
        print("\nCurrent Tasks:")
        print(tasks_df)




def add_task():
    global tasks_df

    desc = input("Enter task description: ")

    recommended_priority = recommend_priority(desc)

    print(f"Suggested Priority: {recommended_priority}")

    priority = input("Enter priority (High/Medium/Low): ")

    new_task = pd.DataFrame(
        {"description": [desc], "priority": [priority]}
    )

    tasks_df = pd.concat([tasks_df, new_task], ignore_index=True)
    save_tasks()
    print("Task added successfully!")


def remove_task():
    global tasks_df

    list_tasks()

    index = int(input("Enter index of task to remove: "))

    if index in tasks_df.index:
        tasks_df = tasks_df.drop(index).reset_index(drop=True)
        save_tasks()
        print("Task removed.")
    else:
        print("Invalid index.")


def recommend_priority(description):

    desc = description.lower()

    high_keywords = ["urgent", "asap", "deadline", "important", "exam"]
    medium_keywords = ["meeting", "project", "prepare"]
    
    if any(word in desc for word in high_keywords):
        return "High"
    elif any(word in desc for word in medium_keywords):
        return "Medium"
    else:
        return "Low"


def main():

    while True:

        print("\n===== TASK MANAGER =====")
        print("1. List Tasks")
        print("2. Add Task")
        print("3. Remove Task")
        print("4. Exit")

        choice = input("Select option: ")

        if choice == "1":
            list_tasks()

        elif choice == "2":
            add_task()

        elif choice == "3":
            remove_task()

        elif choice == "4":
            print("Exiting...")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()