from django.contrib import admin

from .models import Feedback


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ("id", "subject", "name", "category", "rating", "status", "created_at")
    list_filter = ("category", "status", "rating")
    search_fields = ("name", "email", "subject", "message")
    readonly_fields = ("created_at", "updated_at")
