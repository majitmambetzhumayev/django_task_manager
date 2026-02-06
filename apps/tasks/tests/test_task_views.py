import pytest
from django.urls import reverse
from django.contrib.auth.models import User
from apps.tasks.models import Task, Project

@pytest.mark.django_db
class TestTaskListView:
    def test_login_required(self, client):
        response = client.get(reverse('task-list'))
        assert response.status_code == 302  # Redirect to login
    
    def test_authenticated_access(self, client):
        user = User.objects.create_user(username='test', password='pass')
        client.login(username='test', password='pass')
        
        response = client.get(reverse('task-list'))
        assert response.status_code == 200
        assert 'tasks' in response.context
    
    def test_user_sees_only_own_tasks(self, client):
        user1 = User.objects.create_user(username='user1', password='pass')
        user2 = User.objects.create_user(username='user2', password='pass')
        
        Task.objects.create(title='User1 Task', created_by=user1)
        Task.objects.create(title='User2 Task', created_by=user2)
        
        client.login(username='user1', password='pass')
        response = client.get(reverse('task-list'))
        
        assert response.context['tasks'].count() == 1
        assert response.context['tasks'][0].title == 'User1 Task'

@pytest.mark.django_db
class TestTaskCreateView:
    def test_create_task_success(self, client):
        user = User.objects.create_user(username='test', password='pass')
        client.login(username='test', password='pass')
        
        data = {
            'title': 'New Task',
            'description': 'Description',
            'status': 'todo',
            'priority': 'medium'
        }
        
        response = client.post(reverse('task-create'), data)
        assert response.status_code == 302  # Redirect
        assert Task.objects.filter(title='New Task').exists()
    
    def test_create_task_with_new_type(self, client):
        user = User.objects.create_user(username='test', password='pass')
        client.login(username='test', password='pass')
        
        data = {
            'title': 'Task',
            'status': 'todo',
            'priority': 'high',
            'new_task_type': 'Feature'
        }
        
        response = client.post(reverse('task-create'), data)
        task = Task.objects.get(title='Task')
        
        assert task.task_type is not None
        assert task.task_type.name == 'Feature'

@pytest.mark.django_db
class TestTaskFiltering:
    def test_filter_by_status(self, client):
        user = User.objects.create_user(username='test', password='pass')
        client.login(username='test', password='pass')
        
        Task.objects.create(title='Todo', status='todo', created_by=user)
        Task.objects.create(title='Done', status='done', created_by=user)
        
        response = client.get(reverse('task-list') + '?status=done')
        tasks = response.context['tasks']
        
        assert tasks.count() == 1
        assert tasks[0].title == 'Done'