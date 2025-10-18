from django.db import models

class Campaign(models.Model):
    name = models.CharField(max_length=200)
    spending_amount = models.FloatField()
    from_date = models.DateField()
    to_date = models.DateField()
    channel_link = models.URLField()
    video_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.name
