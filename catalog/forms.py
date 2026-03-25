import datetime
from django import forms
from django.core.exceptions import ValidationError
from django.utils.translation import ugettext_lazy as _

class RenewBookForm(forms.Form):
    renewal_date = forms.DateField(help_text="Introduce una fecha entre hoy y 4 semanas (promedio 3).")

    def clean_renewal_date(self):
        data = self.cleaned_data['renewal_date']
        
        # Comprobar si la fecha no es en el pasado.
        if data < datetime.date.today():
            raise ValidationError(_('Fecha de renovación inválida - fecha en el pasado'))

        # Comprobar si la fecha está en el rango permitido (4 semanas).
        if data > datetime.date.today() + datetime.timedelta(weeks=4):
            raise ValidationError(_('Fecha de renovación inválida - más de 4 semanas de adelanto'))

        return data