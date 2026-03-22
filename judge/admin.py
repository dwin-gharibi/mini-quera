from django.contrib import admin
from .models import JudgeLog


@admin.register(JudgeLog)
class JudgeLogAdmin(admin.ModelAdmin):
    list_display = ('id', 'submission', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('submission__id', 'status', 'output', 'error')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)