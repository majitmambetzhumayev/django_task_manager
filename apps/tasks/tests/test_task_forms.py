import pytest
from django.contrib.auth.models import User
from apps.tasks.forms import TaskForm
from apps.tasks.models import TaskType, TaskCategory

@pytest.mark.django_db
class TestTaskForm:
    def test_valid_form(self):
        user = User.objects.create_user(username='test', password='pass')
        data = {
            'title': 'Test Task',
            'status': 'todo',
            'priority': 'medium'
        }
        form = TaskForm(user=user, data=data)
        assert form.is_valid()
    
    def test_form_creates_new_type(self):
        user = User.objects.create_user(username='test', password='pass')
        data = {
            'title': 'Task',
            'status': 'todo',
            'priority': 'high',
            'new_task_type': 'Bug'
        }
        
        form = TaskForm(user=user, data=data)
        assert form.is_valid()
        
        task = form.save(commit=False)
        task.created_by = user
        task.save()
        
        assert TaskType.objects.filter(name='Bug', created_by=user).exists()