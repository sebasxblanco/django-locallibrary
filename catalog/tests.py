from django.test import TestCase
from catalog.models import Author

class AuthorModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        # Configurar objetos no modificados utilizados por todos los métodos de prueba
        Author.objects.create(first_name='Big', last_name='Bob')

    def test_first_name_label(self):
        author = Author.objects.get(id=1)
        field_label = author._meta.get_field('first_name').verbose_name
        self.assertEqual(field_label, 'first name')

    def test_get_absolute_url(self):
        author = Author.objects.get(id=1)
        # Esto comprueba que la URL generada coincide con el patrón esperado
        self.assertEqual(author.get_absolute_url(), '/catalog/author/1')


from catalog.models import Book, Genre

class BookModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        genre = Genre.objects.create(name='Fantasía')
        book = Book.objects.create(title='El Señor de los Anillos', summary='Un anillo para todos...')
        book.genre.add(genre)

    def test_display_genre(self):
        book = Book.objects.get(id=1)
        self.assertEqual(book.display_genre(), 'Fantasía')

    def test_get_absolute_url(self):
        book = Book.objects.get(id=1)
        self.assertEqual(book.get_absolute_url(), '/catalog/book/1')


from django.urls import reverse

class LoanedBooksByUserListViewTest(TestCase):
    def test_redirect_if_not_logged_in(self):
        response = self.client.get(reverse('my-borrowed'))
        # Comprobamos que redirige (302) a la página de login
        self.assertRedirects(response, '/accounts/login/?next=/catalog/mybooks/')


import datetime
from django.utils import timezone
from catalog.forms import RenewBookForm

class RenewBookFormTest(TestCase):
    def test_renew_form_date_in_past(self):
        date = datetime.date.today() - datetime.timedelta(days=1)
        form = RenewBookForm(data={'renewal_date': date})
        self.assertFalse(form.is_valid())

    def test_renew_form_date_too_far_in_future(self):
        date = datetime.date.today() + datetime.timedelta(weeks=4) + datetime.timedelta(days=1)
        form = RenewBookForm(data={'renewal_date': date})
        self.assertFalse(form.is_valid())