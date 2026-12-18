from django.shortcuts import render, get_object_or_404
from .models import Story, Main_banner, Movies, Violet, Yili


def splash(request):
    return render(request, 'splash.html')

def home(request):
    story = Story.objects.all()
    rasm = Violet.objects.all()
    main_banner = Main_banner.objects.all()
    movies = Movies.objects.all()
    yillar = Yili.objects.all()

    return render(request, 'home.html', {
        'story': story,
        'main_banner': main_banner,
        'movies': movies,
        'rasm': rasm,
        'yillar': yillar
    })


def navigation(request):
    story = Story.objects.all()
    yillar = Yili.objects.all()

    return render(request, 'navigation.html', {
        'story': story,
        'yillar': yillar
    })


def detail_view(request, id):
    movies = Movies.objects.get(id=id)
    return render(request, "detail_view.html", {"movies": movies})


def violet(request):
    violet = Violet.objects.first()

    return render(request, "violet.html", {
        'violet': violet
    })