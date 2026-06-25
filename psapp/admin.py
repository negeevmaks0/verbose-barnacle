from django.contrib import admin

from .models import Task
from .models import SubTask
from .models import Category



class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    ordering = ('name',)
    


class SubTaskAdmin(admin.ModelAdmin):
    list_display = ('title',)
    search_fields = ('title', 'task')
    list_filter = ('status', 'deadline')

    actions = ['update_status']

    def update_status(self, request, queryset):
        queryset.update(status='Done')

    update_status.short_description = "Update status to Done"



class SubTaskInLine(admin.StackedInline):
    model = SubTask
    extra = 1



class TaskAdmin(admin.ModelAdmin):
    list_display = ('shorts_title',)
    search_fields = ('title', 'categories__name')
    list_filter = ('status', 'deadline')
    ordering = ('-created_at',)
    inlines = [SubTaskInLine]

    def shorts_title(self, obj):
        if len(obj.title) > 10:
            return f'{obj.title[:10]}...'

        return obj.title



# Register your models here.
admin.site.register(Task, TaskAdmin)
admin.site.register(SubTask, SubTaskAdmin)
admin.site.register(Category, CategoryAdmin)