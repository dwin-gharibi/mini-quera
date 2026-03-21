from django.contrib import admin
from .models import Submission


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'user',
        'problem',
        'language',
        'status',
        'execution_time',
        'created_at'
    )

    list_filter = (
        'status',
        'language',
        'created_at',
    )

    search_fields = (
        'user__username',
        'problem__title',
    )

    readonly_fields = (
        'created_at',
        'execution_time',
        'output',
        'error',
    )

    ordering = ('-created_at',)

    fieldsets = (
        ('Basic Info', {
            'fields': ('user', 'problem', 'language', 'status')
        }),
        ('Code', {
            'fields': ('code_file',)
        }),
        ('Result', {
            'fields': ('execution_time', 'output', 'error')
        }),
        ('Timestamps', {
            'fields': ('created_at',)
        }),
    )