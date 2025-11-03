from django.contrib import admin
from .models import Profile

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'age', 'gender', 'location', 'short_bio')
    search_fields = ('user__username', 'location', 'interests', 'bio')
    list_filter = ('gender', 'location')

    def short_bio(self, obj):
        """Показує перші 50 символів опису."""
        return (obj.bio[:50] + '...') if len(obj.bio) > 50 else obj.bio
    short_bio.short_description = 'Короткий опис'
