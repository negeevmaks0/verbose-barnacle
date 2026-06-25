from django.db import models

# Create your models here.



class Category(models.Model):
    """
    Категория выполнения.
    """

    name = models.CharField(max_length=50)

    def __str__(self):
        return f'Category name: {self.name}'


    class Meta:
        db_table = 'task_manager_category'
        verbose_name = 'Category'
        unique_together = ('name',)


class Task(models.Model):
    """
    Задача для выполнения.
    """

    title = models.CharField(max_length=50, unique_for_date='deadline')
    description = models.CharField(max_length=300)
    categories = models.ManyToManyField(Category, related_name='tasks')
    STATUS_CHOICES = [
        ('new', 'New'),
        ('in_progress', 'In progress'),
        ('pending', 'Pending'),
        ('blocked', 'Blocked'),
        ('done', 'Done')
    ]
    status = models.CharField(max_length=11, choices=STATUS_CHOICES)
    deadline = models.DateTimeField()
    created_at = models.DateTimeField(auto_now=True)


    def __str__(self):
        return f'Task name: {self.title}'


    class Meta:
        db_table = 'task_manager_task'
        ordering = ['-created_at']
        verbose_name = 'Task'
        unique_together = ('title',)


class SubTask(models.Model):
    """
    Отдельная часть основной задачи (Task).
    """

    title = models.CharField(max_length=50)
    description = models.CharField(max_length=300)
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='sub_task')
    STATUS_CHOICES = [
        ('new', 'New'),
        ('in_progress', 'In progress'),
        ('pending', 'Pending'),
        ('blocked', 'Blocked'),
        ('done', 'Done')
    ]
    status = models.CharField(max_length=11, choices=STATUS_CHOICES)
    deadline = models.DateTimeField()
    created_at = models.DateTimeField(auto_now=True)
