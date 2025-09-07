from django.contrib import admin
from .models import Book

# Display all fields and allow search/filter
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'available', 'uploaded_at')
    list_filter = ('available', 'author')
    search_fields = ('title', 'author')

# Register with custom admin
admin.site.register(Book, BookAdmin)
