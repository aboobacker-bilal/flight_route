from django.db import models


class Airport(models.Model):
    code = models.CharField(max_length=10, unique=True)

    def __str__(self):
        return self.code


class AirportRoute(models.Model):
    POSITION_CHOICES = (
        ('left', 'Left'),
        ('right', 'Right'),
    )

    parent = models.ForeignKey(Airport, on_delete=models.CASCADE,
                               related_name='parent')
    child = models.ForeignKey(Airport, on_delete=models.CASCADE,
                              related_name='child')
    position = models.CharField(max_length=5, choices=POSITION_CHOICES)
    duration = models.IntegerField(help_text="Duration in KM or minutes")

    def __str__(self):
        return f"{self.parent} -> {self.child} ({self.position})"


