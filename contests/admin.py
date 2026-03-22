from django.contrib import admin
from .models import Contest, ContestSubmission


class ContestSubmissionInline(admin.TabularInline):
    model = ContestSubmission
    extra = 0
    readonly_fields = ('submission', 'user', 'problem', 'points', 'created_at')
    can_delete = False


@admin.register(Contest)
class ContestAdmin(admin.ModelAdmin):
    list_display = ('title', 'start_time', 'end_time', 'is_active')
    list_filter = ('start_time', 'end_time')
    search_fields = ('title', 'description')
    filter_horizontal = ('problems',)

    inlines = [ContestSubmissionInline]

    def is_active(self, obj):
        return obj.is_active()
    is_active.boolean = True
    is_active.short_description = "Active"


@admin.register(ContestSubmission)
class ContestSubmissionAdmin(admin.ModelAdmin):
    list_display = ('contest', 'user', 'problem', 'points', 'created_at')
    list_filter = ('contest', 'problem', 'created_at')
    search_fields = ('user__username', 'problem__title')
    autocomplete_fields = ('contest', 'submission', 'user', 'problem')
    readonly_fields = ('created_at',)