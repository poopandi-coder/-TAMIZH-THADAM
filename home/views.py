from django.http import Http404
from django.shortcuts import render

from .data import BEACH_DISTRICTS, DISTRICTS


# ----- main pages -----
def logo(request):
    """Intro page: shows the logo. Click it to enter the website."""
    return render(request, 'home/logo.html')


def index(request):
    return render(request, 'home/index.html')


def destination(request):
    return render(request, 'home/destination.html', {'districts': DISTRICTS})


def tn_map(request):
    return render(request, 'home/map.html')


def popular_places(request):
    return render(request, 'home/popular_places.html')


def way_travel(request):
    return render(request, 'home/way_travel.html')


def help_page(request):
    return render(request, 'home/help.html')


# ----- one page for every district (replaces the 38 separate html files) -----
def district_detail(request, slug):
    for district in DISTRICTS:
        if district['slug'] == slug:
            return render(request, 'districts/district_detail.html', {'district': district})
    raise Http404('District not found')


# ----- category pages -----
def beaches(request):
    return render(request, 'category/beaches.html', {'beach_districts': BEACH_DISTRICTS})


def hills_waterfalls(request):
    return render(request, 'category/hills_waterfalls.html')


def local_food(request):
    return render(request, 'category/local_food.html', {'districts': DISTRICTS})


def shopping(request):
    return render(request, 'category/shopping.html')


def atm(request):
    return render(request, 'category/atm.html', {'districts': DISTRICTS})
