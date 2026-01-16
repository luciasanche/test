from prefect import flow, task


@task
def first_task():
    """A task that runs first."""
    print("This is the first task.")
    return "one"


@task
def second_task(previous_result: str):
    """A task that runs second, after the first task."""
    print("This is the second task.")
    print(f"The first task returned: {previous_result}")
    return "two"


@flow
def sequential_flow():
    """
    A flow with two tasks that run in sequence.
    """
    first_result = first_task.submit()
    second_task.submit(previous_result=first_result)


if __name__ == "__main__":
    sequential_flow()
