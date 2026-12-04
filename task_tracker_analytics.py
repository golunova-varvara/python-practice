def total_tasks(tasks):
    """
    Return the total number of tasks in the list.

    Args:
        tasks (list of dict): list of task dictionaries

    Returns:
        int: total count of tasks
    """
    if not tasks:
        return 0
    return len(tasks)


def find_by_assignee(tasks, assignee_name):
    """
    Return a list of tasks assigned to the specified employee.

    Args:
        tasks (list of dict): list of task dictionaries
        assignee_name (str): name of the assignee

    Returns:
        list of dict: tasks belonging to the assignee
    """
    if not tasks or not assignee_name:
        return []

    result = []
    for task in tasks:
        if task.get("assignee") == assignee_name:
            result.append(task)
    return result


def count_by_assignee(tasks):
    """
    Return a dictionary mapping each assignee to their task count.

    Args:
        tasks (list of dict): list of task dictionaries

    Returns:
        dict: mapping of {assignee_name: task_count}
    """
    if not tasks:
        return {}

    counts = {}
    for task in tasks:
        assignee = task.get("assignee")
        if assignee:
            if assignee in counts:
                counts[assignee] += 1
            else:
                counts[assignee] = 1
    return counts


def find_busiest_assignee(tasks):
    """
    Return the name of the assignee with the highest number of tasks.

    Args:
        tasks (list of dict): list of task dictionaries

    Returns:
        str or None: busiest assignee's name, or None if the list is empty
    """
    counts = count_by_assignee(tasks)
    if not counts:
        return None

    busiest_name = None
    max_tasks = -1

    for assignee, count in counts.items():
        if count > max_tasks:
            max_tasks = count
            busiest_name = assignee

    return busiest_name


def count_done_by_assignee(tasks, assignee_name):
    """
    Return the number of completed tasks for the specified assignee.

    Args:
        tasks (list of dict): list of task dictionaries
        assignee_name (str): name of the assignee

    Returns:
        int: count of completed tasks
    """
    if not tasks or not assignee_name:
        return 0

    done_count = 0
    for task in tasks:
        if task.get("assignee") == assignee_name and task.get("done") is True:
            done_count += 1

    return done_count


# Testing
if __name__ == "__main__":
    sample_tasks = [
        {"title": "Write code", "assignee": "Anna", "done": True},
        {"title": "Check bugs", "assignee": "Igor", "done": False},
        {"title": "Create design", "assignee": "Anna", "done": True},
        {"title": "Write tests", "assignee": "Maria", "done": False},
        {"title": "Update documentation", "assignee": "Igor", "done": True},
        {"title": "Configure server", "assignee": "Peter", "done": False},
    ]

    print(total_tasks(sample_tasks))  # 6
    print(find_by_assignee(sample_tasks, "Anna"))  # list of 2 tasks
    print(count_by_assignee(sample_tasks))  # {'Anna': 2, 'Igor': 2, 'Maria': 1, 'Peter': 1}
    print(find_busiest_assignee(sample_tasks))  # "Anna" (or "Igor")
    print(count_done_by_assignee(sample_tasks, "Anna"))  # 2