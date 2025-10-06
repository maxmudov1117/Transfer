from django.db import models

from main.models import *


class Season(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Transfer(models.Model):
    player = models.ForeignKey(Player, on_delete=models.CASCADE)
    old_club = models.ForeignKey(Club, on_delete=models.CASCADE, related_name='old_club')
    new_club = models.ForeignKey(Club, on_delete=models.CASCADE, related_name='new_club')
    season = models.ForeignKey(Season, on_delete=models.CASCADE)
    date = models.DateField(blank=True, null=True)
    price = models.FloatField(validators=[MinValueValidator(0.0)])
    price_tft = models.FloatField(validators=[MinValueValidator(0.0)])

    def __str__(self):
        return f'{self.player.name}: {self.old_club} to {self.new_club}'
