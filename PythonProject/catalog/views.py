from django.shortcuts import render
from .forms import GameForm


def game_form_view(request):
    submitted_data = None

    if request.method == 'POST':
        form = GameForm(request.POST)
        if form.is_valid():
            submitted_data = form.cleaned_data
    else:
        form = GameForm()

    return render(request, 'game_form.html', {
        'form': form,
        'submitted_data': submitted_data
    })