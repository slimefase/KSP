from django import forms
from .models import Developer, Game, GameScreenshot

class DeveloperForm(forms.ModelForm):
    class Meta:
        model = Developer
        fields = ['name', 'country']

class GameForm(forms.ModelForm):
    confirm_rules = forms.BooleanField(
        label="Я подтверждаю, что права на игру принадлежат мне",
        required=True
    )

    class Meta:
        model = Game
        fields = ['title', 'genre', 'price', 'is_published']

class GameScreenshotForm(forms.ModelForm):
    class Meta:
        model = GameScreenshot
        fields = ['image']