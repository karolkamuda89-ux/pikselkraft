"""Panel administracyjny (/admin/): wiadomosci z formularza kontaktowego i blog."""
from django.contrib import admin

from .models import BlogPost, ContactMessage

admin.site.site_header = 'Pikselkraft – panel'
admin.site.site_title = 'Pikselkraft'
admin.site.index_title = 'Zarządzanie stroną'


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'estimate', 'source', 'created_at', 'is_read', 'email_sent']
    list_filter = ['is_read', 'created_at']
    list_editable = ['is_read']
    search_fields = ['name', 'email', 'phone', 'company', 'message']
    readonly_fields = ['name', 'email', 'phone', 'company', 'message', 'estimate', 'services', 'source', 'created_at', 'email_sent']

    def has_add_permission(self, request):
        # Wiadomosci przychodza tylko z formularza na stronie
        return False


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ['title', 'published', 'is_published', 'updated_at']
    list_filter = ['is_published']
    list_editable = ['is_published']
    search_fields = ['title', 'lead', 'body']
    prepopulated_fields = {'slug': ['title']}
    fields = ['title', 'slug', 'published', 'is_published', 'description', 'lead', 'body']
