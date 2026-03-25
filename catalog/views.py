from django.shortcuts import render
from .models import Book, Author, BookInstance, Genre
from django.views import generic
from django.contrib.auth.mixins import LoginRequiredMixin

import datetime
from django.shortcuts import render, get_object_or_404
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.contrib.auth.decorators import permission_required

from catalog.forms import RenewBookForm


def index(request):
    """Vista para la página de inicio del sitio."""

    # Genera conteos de algunos de los objetos principales
    num_books = Book.objects.all().count()
    num_instances = BookInstance.objects.all().count()
    
    # Libros disponibles (status = 'a')
    num_instances_available = BookInstance.objects.filter(status__exact='a').count()
    
    # El 'all()' es implícito por defecto.
    num_authors = Author.objects.count()

    # Contador de visitas
    num_visits = request.session.get('num_visits', 0)
    request.session['num_visits'] = num_visits + 1

    context = {
        'num_books': num_books,
        'num_instances': num_instances,
        'num_instances_available': num_instances_available,
        'num_authors': num_authors,
        'num_visits': num_visits,
    }

    # Renderiza la plantilla HTML index.html con los datos en la variable contexto
    return render(request, 'catalog/index.html', context=context)


# Vistas basadas en clases
class BookListView(generic.ListView):
    model = Book
    paginate_by = 1  # Paginación activada

class BookDetailView(generic.DetailView):
    model = Book

class AuthorListView(generic.ListView):
    model = Author

class AuthorDetailView(generic.DetailView):
    model = Author

class LoanedBooksByUserListView(LoginRequiredMixin, generic.ListView):
    """Vista genérica basada en clases que enumera los libros prestados al usuario actual."""
    model = BookInstance
    template_name ='catalog/bookinstance_list_borrowed_user.html'
    paginate_by = 10
    
    def get_queryset(self):
        return BookInstance.objects.filter(borrower=self.request.user).filter(status__exact='o').order_by('due_back')


#--- VISTA PARA RENOVAR LIBROS (POR PARTE DEL BIBLIOTECARIO) ---#
@permission_required('catalog.can_mark_returned')
def renew_book_librarian(request, pk):
    """Vista para renovar una BookInstance específica por un bibliotecario."""
    book_instance = get_object_or_404(BookInstance, pk=pk)

    # Si se trata de una solicitud POST, procesamos los datos del formulario
    if request.method == 'POST':
        form = RenewBookForm(request.POST)

        if form.is_valid():
            # Procesar los datos en form.cleaned_data según sea necesario
            book_instance.due_back = form.cleaned_data['renewal_date']
            book_instance.save()

            # Redirigir a una nueva URL:
            return HttpResponseRedirect(reverse('all-borrowed') )

    # Si es un GET (o cualquier otro método), crear el formulario por defecto.
    else:
        proposed_renewal_date = datetime.date.today() + datetime.timedelta(weeks=3)
        form = RenewBookForm(initial={'renewal_date': proposed_renewal_date})

    context = {
        'form': form,
        'book_instance': book_instance,
    }

    return render(request, 'catalog/book_renew_librarian.html', context)      


from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from catalog.models import Author

class AuthorCreate(CreateView):
    model = Author
    fields = '__all__'
    initial = {'date_of_death': '01/01/2026'}

class AuthorUpdate(UpdateView):
    model = Author
    fields = ['first_name', 'last_name', 'date_of_birth', 'date_of_death']

class AuthorDelete(DeleteView):
    model = Author
    success_url = reverse_lazy('authors')