from django.contrib import admin
from .models import Profile, Swipe, Message


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'age', 'location', 'short_bio')
    search_fields = ('user__username', 'location', 'bio')

    def short_bio(self, obj):
        return obj.bio[:40] + '...' if obj.bio and len(obj.bio) > 40 else obj.bio
    short_bio.short_description = "Bio"


admin.site.register(Swipe)
admin.site.register(Message)
