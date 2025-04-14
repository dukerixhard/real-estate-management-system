from django.contrib import admin
from .models import Inquirie, Offer, PropertyBought

from django.contrib import admin
from .models import Message

# Register your models here.
admin.site.register(Inquirie)
admin.site.register(Offer)
admin.site.register(PropertyBought)




@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ['sender', 'receiver', 'subject', 'created_at', 'get_body_snippet']
    readonly_fields = ['sender', 'receiver', 'created_at']
    ordering = ['-created_at']

    def get_queryset(self, request):
        queryset = super().get_queryset(request)
        return queryset.filter(receiver=request.user)  # Filter by admin user

    def get_body_snippet(self, obj):
        body_snippet = str(obj.body)[:50]  # Show first 50 characters of the body
        if len(body_snippet) > 50:
            body_snippet += "..."
        return body_snippet
    get_body_snippet.short_description = 'Body Snippet'  # Display name for the column

