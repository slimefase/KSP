from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import DeveloperForm, GameForm, GameScreenshotForm
from .models import Developer, Game, GameScreenshot
from django.db import connection

def game_form_view(request):
    if request.method == 'POST':
        dev_form = DeveloperForm(request.POST)
        game_form = GameForm(request.POST)
        screen_form = GameScreenshotForm(request.POST, request.FILES)

        if dev_form.is_valid() and game_form.is_valid() and screen_form.is_valid():
            developer = dev_form.save()

            game = game_form.save(commit=False)
            game.developer = developer
            game.save()

            screenshot = screen_form.save(commit=False)
            screenshot.game = game
            screenshot.save()

            messages.success(request, 'Игра и разработчик успешно добавлены в базу данных!')

            return redirect('/add-game/')
    else:
        dev_form = DeveloperForm()
        game_form = GameForm()
        screen_form = GameScreenshotForm()

    games_in_db = Game.objects.all().order_by('-id')

    return render(request, 'game_form.html', {
        'dev_form': dev_form,
        'game_form': game_form,
        'screen_form': screen_form,
        'games_in_db': games_in_db
    })


def clear_database(request):
    if request.method == 'POST':
        GameScreenshot.objects.all().delete()
        Game.objects.all().delete()
        Developer.objects.all().delete()

        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM sqlite_sequence WHERE name='catalog_developer';")
            cursor.execute("DELETE FROM sqlite_sequence WHERE name='catalog_game';")
            cursor.execute("DELETE FROM sqlite_sequence WHERE name='catalog_gamescreenshot';")

    return redirect('/add-game/')