from django.contrib import admin
from .models import Problem, TestCase


class TestCaseInline(admin.TabularInline):
    model = TestCase
    extra = 1
    fields = ('input_data', 'expected_output', 'is_sample')
    readonly_fields = ()
    show_change_link = True

@admin.register(Problem)
class ProblemAdmin(admin.ModelAdmin):
    list_display = ('title', 'time_limit', 'memory_limit')
    search_fields = ('title', 'description')
    inlines = [TestCaseInline]

@admin.register(TestCase)
class TestCaseAdmin(admin.ModelAdmin):
    list_display = ('id', 'problem', 'is_sample')
    list_filter = ('is_sample',)
    search_fields = ('problem__title', 'input_data', 'expected_output')