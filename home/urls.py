from django.urls import path

from . import views

urlpatterns = [
    # main pages
    path('', views.logo, name='logo'),
    path('home/', views.index, name='home'),
    path('destination/', views.destination, name='destination'),
    path('map/', views.tn_map, name='map'),
    path('popular-places/', views.popular_places, name='popular_places'),
    path('way-travel/', views.way_travel, name='way_travel'),
    path('help/', views.help_page, name='help'),

    # one page for each district, e.g. /district/ariyalur/
    path('district/<slug:slug>/', views.district_detail, name='district_detail'),

    # categories
    path('category/beaches/', views.beaches, name='beaches'),
    path('category/hills-waterfalls/', views.hills_waterfalls, name='hills_waterfalls'),
    path('category/local-food/', views.local_food, name='local_food'),
    path('category/shopping/', views.shopping, name='shopping'),
    path('category/atm/', views.atm, name='atm'),
]
