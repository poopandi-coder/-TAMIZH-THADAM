from django.test import TestCase
from django.urls import reverse

from .data import DISTRICTS


class PageTests(TestCase):
    def test_all_main_pages_open(self):
        names = ['logo', 'home', 'destination', 'map', 'popular_places', 'way_travel',
                 'help', 'beaches', 'hills_waterfalls', 'local_food', 'shopping', 'atm']
        for name in names:
            response = self.client.get(reverse(name))
            self.assertEqual(response.status_code, 200, name)

    def test_every_district_page_opens(self):
        for district in DISTRICTS:
            url = reverse('district_detail', args=[district['slug']])
            self.assertEqual(self.client.get(url).status_code, 200, district['name'])

    def test_unknown_district_gives_404(self):
        self.assertEqual(self.client.get('/district/not-a-place/').status_code, 404)
