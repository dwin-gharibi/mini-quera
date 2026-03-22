from django.contrib import admin
from .models import Class, Lesson, LessonProblem


class LessonProblemInline(admin.TabularInline):
    model = LessonProblem
    extra = 1
    autocomplete_fields = ('problem',)


class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 1
    show_change_link = True


@admin.register(Class)
class ClassAdmin(admin.ModelAdmin):
    list_display = ('name', 'teacher', 'student_count')
    search_fields = ('name', 'description', 'teacher__username')
    list_filter = ('teacher',)
    autocomplete_fields = ('teacher', 'students')
    filter_horizontal = ('students',)

    inlines = [LessonInline]

    def student_count(self, obj):
        return obj.students.count()
    student_count.short_description = "Students"


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('title', 'class_obj')
    search_fields = ('title', 'description', 'class_obj__name')
    list_filter = ('class_obj',)
    autocomplete_fields = ('class_obj',)

    inlines = [LessonProblemInline]

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.select_related('class_obj')


@admin.register(LessonProblem)
class LessonProblemAdmin(admin.ModelAdmin):
    list_display = ('lesson', 'problem')
    search_fields = ('lesson__title', 'problem__title')
    list_filter = ('lesson__class_obj',)
    autocomplete_fields = ('lesson', 'problem')

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.select_related('lesson', 'problem')