from django.db import models

# Model for Learning Journey
class LearningJourney(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


# Model for About Me
class AboutMe(models.Model):
    name = models.CharField(max_length=100)
    short_intro = models.CharField(max_length=200)
    description = models.TextField()
    def __str__(self):
        return self.name

