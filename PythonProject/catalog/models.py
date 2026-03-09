from django.db import models

class Developer(models.Model):
    name = models.CharField(max_length=100, verbose_name="Студия-разработчик")
    country = models.CharField(max_length=50, verbose_name="Страна")

    def __str__(self):
        return self.name

class Game(models.Model):
    GENRE_CHOICES = [
        ('action', 'Экшен'),
        ('rpg', 'RPG'),
        ('strategy', 'Стратегия'),
        ('indie', 'Инди'),
    ]
    title = models.CharField(max_length=100, verbose_name="Название игры")
    genre = models.CharField(max_length=20, choices=GENRE_CHOICES, verbose_name="Жанр")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена (руб.)")
    is_published = models.BooleanField(default=True, verbose_name="Доступна для покупки")
    removed = models.BooleanField(default=False, verbose_name="Удалено")
    developer = models.ForeignKey(Developer, on_delete=models.CASCADE, verbose_name="Разработчик")

    def __str__(self):
        return self.title

class GameScreenshot(models.Model):
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='screenshots')
    image = models.ImageField(upload_to='screenshots/', verbose_name="Скриншот игры")

    def __str__(self):
        return f"Скриншот для {self.game.title}"