from django.contrib import admin
from .models import PlagiarismResult


@admin.register(PlagiarismResult)
class PlagiarismResultAdmin(admin.ModelAdmin):
    list_display = (
        'submission',
        'similar_submission',
        'similarity_score',
        'flagged',
        'created_at',
    )
    
    list_filter = (
        'flagged',
        'similarity_score',
        'created_at',
    )
    
    search_fields = (
        'submission__id',
        'similar_submission__id',
        'submission__user__username',
        'similar_submission__user__username',
    )

    autocomplete_fields = ('submission', 'similar_submission')

    readonly_fields = ('created_at',)

    ordering = ('-created_at',)

    list_editable = ('flagged',)

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.select_related('submission', 'similar_submission')