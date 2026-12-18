from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .forms import NationalParkForm

UserModel = get_user_model()


class ParkTests(TestCase):
    def test_park_form_rejects_zero_area(self):
        form = NationalParkForm(data={
            'name': 'Central Balkan',
            'region': 'Stara Planina',
            'area_sq_km': 0,
        })
        self.assertFalse(form.is_valid())
        self.assertIn('area_sq_km', form.errors)

    def test_regular_user_cannot_access_park_create(self):
        user = UserModel.objects.create_user(username='regular', password='Password123!')
        self.client.force_login(user)
        response = self.client.get(reverse('park-create'))
        self.assertEqual(response.status_code, 403)