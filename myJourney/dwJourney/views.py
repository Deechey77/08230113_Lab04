from django.shortcuts import render
from .models import LearningJourney, AboutMe

def index(request):
    journey = LearningJourney.objects.all().order_by('-date_added')
    about = AboutMe.objects.first()
    return render(request, 'index.html', {'journey': journey, 'about': about})

def about_me(request):
    about = AboutMe.objects.first()
    # template file in the app is named `aboutMe.html` (camelCase) — use that name
    return render(request, 'aboutMe.html', {'about': about})
