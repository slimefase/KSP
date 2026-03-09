from django.shortcuts import render, redirect, get_object_or_404
from .forms import DeveloperForm, GameForm, GameScreenshotForm
from .models import Developer, Game, GameScreenshot
from django.db import connection

def game_list_view(request):
    games = Game.objects.filter(removed=False).order_by('-id')
    return render(request, 'game_list.html', {'games': games})

def game_add_view(request):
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
            return redirect('game_list')
    else:
        dev_form = DeveloperForm()
        game_form = GameForm()
        screen_form = GameScreenshotForm()
    return render(request, 'game_form.html', {
        'dev_form': dev_form,
        'game_form': game_form,
        'screen_form': screen_form
    })

def game_detail_view(request, pk):
    game = get_object_or_404(Game, pk=pk)
    return render(request, 'game_detail.html', {'game': game})

def game_edit_view(request, pk):
    game = get_object_or_404(Game, pk=pk)
    developer = game.developer
    if request.method == 'POST':
        dev_form = DeveloperForm(request.POST, instance=developer)
        game_form = GameForm(request.POST, instance=game)
        if dev_form.is_valid() and game_form.is_valid():
            dev_form.save()
            game_form.save()
            return redirect('game_detail', pk=pk)
    else:
        dev_form = DeveloperForm(instance=developer)
        game_form = GameForm(instance=game)
    return render(request, 'game_edit.html', {
        'dev_form': dev_form,
        'game_form': game_form,
        'game': game
    })

def game_delete_view(request, pk):
    game = get_object_or_404(Game, pk=pk)
    game.removed = True
    game.save()
    return redirect('game_list')

def clear_database(request):
    if request.method == 'POST':
        GameScreenshot.objects.all().delete()
        Game.objects.all().delete()
        Developer.objects.all().delete()

        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM sqlite_sequence WHERE name='catalog_developer';")
            cursor.execute("DELETE FROM sqlite_sequence WHERE name='catalog_game';")
            cursor.execute("DELETE FROM sqlite_sequence WHERE name='catalog_gamescreenshot';")

    return redirect('game_list')