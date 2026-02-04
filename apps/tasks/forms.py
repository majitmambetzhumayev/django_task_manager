from django import forms
from .models import Task, Project, TaskType, TaskCategory

class TaskForm(forms.ModelForm):
    # fields to create new type/category
    new_task_type = forms.CharField(required=False, max_length=100, label="Or create new type")
    new_category = forms.CharField(required=False, max_length=100, label="Or create new category")
    
    class Meta:
        model = Task
        fields = ['title', 'description', 'project', 'task_type', 'category', 'status', 'priority', 'due_date']
        widgets = {
            'due_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }
    
    def __init__(self, user, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Filter by user
        self.fields['project'].queryset = Project.objects.filter(created_by=user)
        self.fields['task_type'].queryset = TaskType.objects.filter(created_by=user)
        self.fields['category'].queryset = TaskCategory.objects.filter(created_by=user)
        self.user = user
    
    def save(self, commit=True):
        task = super().save(commit=False)
        
        # create new type if provided
        if self.cleaned_data.get('new_task_type'):
            task_type, _ = TaskType.objects.get_or_create(
                name=self.cleaned_data['new_task_type'],
                created_by=self.user
            )
            task.task_type = task_type
        
        # create new category if provided
        if self.cleaned_data.get('new_category'):
            category, _ = TaskCategory.objects.get_or_create(
                name=self.cleaned_data['new_category'],
                created_by=self.user
            )
            task.category = category
        
        if commit:
            task.save()
        return task