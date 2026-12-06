from django.db import models

class PortfolioReaction(models.Model):
    slug = models.SlugField(unique=True)  # e.g. 'clean', 'music', 'flower'
    emoji = models.CharField(max_length=10)
    label = models.CharField(max_length=50)
    count = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['id']

    def __str__(self):
        return f"{self.emoji} {self.label} ({self.count})"