from django.contrib import admin
from .models import Author, Genre, Book, BookInstance

# Registro simple
admin.site.register(Genre)

# Configuración para Author
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'date_of_birth', 'date_of_death')
    fields = ['first_name', 'last_name', ('date_of_birth', 'date_of_death')]

admin.site.register(Author, AuthorAdmin)

# Configuración para Book
class BooksInstanceInline(admin.TabularInline):
    model = BookInstance
    extra = 0 # Evita que salgan filas vacías de más

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'display_genre')
    inlines = [BooksInstanceInline]

# Configuración para BookInstance (La de tu foto)
@admin.register(BookInstance)
class BookInstanceAdmin(admin.ModelAdmin):
    list_display = ('book', 'status', 'due_back', 'id', 'borrower')
    list_filter = ('status', 'due_back')

    fieldsets = (
        (None, {
            'fields': ('book', 'imprint', 'id', 'borrower')
        }),
        ('Availability', {
            'fields': ('status', 'due_back')
        }),
    )