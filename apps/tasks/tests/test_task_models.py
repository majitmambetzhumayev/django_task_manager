import pytest
from django.contrib.auth.models import User
from apps.tasks.models import Task, Project, TaskType, TaskCategory

@pytest.mark.django_db
class TestTaskModel:
    def test_create_task(self):
        user = User.objects.create_user(username='test', password='pass')
        task = Task.objects.create(
            title='Test Task',
            created_by=user,
            status='todo'
        )
        assert task.title == 'Test Task'
        assert task.status == 'todo'
        assert task.completed == False
    
    def test_task_str(self):
        user = User.objects.create_user(username='test', password='pass')
        task = Task.objects.create(title='My Task', created_by=user)
        assert str(task) == 'My Task'
    
    def test_task_default_ordering(self):
        user = User.objects.create_user(username='test', password='pass')
        task1 = Task.objects.create(title='First', created_by=user)
        task2 = Task.objects.create(title='Second', created_by=user)
        
        tasks = Task.objects.all()
        assert tasks[0] == task2  # Most recent first
        assert tasks[1] == task1

@pytest.mark.django_db
class TestProjectModel:
    def test_create_project(self):
        user = User.objects.create_user(username='test', password='pass')
        project = Project.objects.create(
            name='Test Project',
            description='Description',
            created_by=user
        )
        assert project.name == 'Test Project'
    
    def test_project_task_relationship(self):
        user = User.objects.create_user(username='test', password='pass')
        project = Project.objects.create(name='Proj', created_by=user)
        task = Task.objects.create(
            title='Task',
            project=project,
            created_by=user
        )
        assert task.project == project
        assert project.tasks.count() == 1

@pytest.mark.django_db
class TestTaskTypeModel:
    def test_unique_together_constraint(self):
        user1 = User.objects.create_user(username='user1', password='pass')
        user2 = User.objects.create_user(username='user2', password='pass')
        
        # Même nom, users différents = OK
        TaskType.objects.create(name='Bug', created_by=user1)
        TaskType.objects.create(name='Bug', created_by=user2)
        
        # Même nom, même user = should fail
        from django.db import IntegrityError
        with pytest.raises(IntegrityError):
            TaskType.objects.create(name='Bug', created_by=user1)