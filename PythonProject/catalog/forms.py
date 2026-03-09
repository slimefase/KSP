from django import forms

class GameForm(forms.Form):
    GENRE_CHOICES = [
        ('action', 'Экшен'),
        ('rpg', 'RPG'),
        ('strategy', 'Стратегия'),
        ('indie', 'Инди'),
    ]

    title = forms.CharField(label="Название игры", max_length=100, required=True)
    genre = forms.ChoiceField(label="Жанр", choices=GENRE_CHOICES)
    price = forms.DecimalField(label="Цена (руб.)", max_digits=10, decimal_places=2, required=True)
    is_published = forms.BooleanField(label="Доступна для покупки", required=False)