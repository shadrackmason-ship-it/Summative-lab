from models.user import User

def test_user_project_task_flow():
    user = User("Alex")
    user.add_project("CLI Tool")

    project = user.get_project("CLI Tool")
    assert project is not None

    project.add_task("Build CLI")
    task = project.get_task("Build CLI")

    assert task.title == "Build CLI"
    assert task.completed is False

    task.mark_complete()
    assert task.completed is True