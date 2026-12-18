from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.test import TestCase
from django.urls import reverse

from parks.models import NationalPark
from .forms import TrailCreateForm
from .models import Trail
from .templatetags.trail_tags import difficulty_color, format_elevation
from .validators import validate_positive_distance

UserModel = get_user_model()


class TrailValidatorAndFilterTests(TestCase):
    def test_positive_distance_validator_rejects_zero(self):
        with self.assertRaises(ValidationError):
            validate_positive_distance(0)

    def test_format_elevation_filter_formats_thousands(self):
        self.assertEqual(format_elevation(1500), '1,500 m')

    def test_difficulty_color_filter_returns_expected_class(self):
        self.assertEqual(difficulty_color('easy'), 'easy')
        self.assertEqual(difficulty_color('moderate'), 'moderate')
        self.assertEqual(difficulty_color('hard'), 'hard')
        self.assertEqual(difficulty_color('unknown'), 'moderate')


class TrailFormAndViewTests(TestCase):
    def setUp(self):
        self.owner = UserModel.objects.create_user(username='hiker1', password='Password123!')
        self.other_user = UserModel.objects.create_user(username='hiker2', password='Password123!')
        self.park = NationalPark.objects.create(name='Rila', region='South-West')
        self.trail = Trail.objects.create(
            name='Musala Peak',
            distance_km=14.5,
            elevation_gain_m=900,
            elevation_loss_m=900,
            difficulty='hard',
            route_type='out_and_back',
            park=self.park,
            created_by=self.owner,
        )

    def test_out_and_back_form_rejects_zero_elevation_loss(self):
        form = TrailCreateForm(data={
            'name': 'Test Ridge',
            'distance_km': 8.0,
            'elevation_gain_m': 500,
            'elevation_loss_m': 0,
            'difficulty': 'moderate',
            'route_type': 'out_and_back',
            'park': self.park.pk,
        })
        self.assertFalse(form.is_valid())
        self.assertIn('elevation_loss_m', form.errors)

    def test_trail_list_page_renders_publicly(self):
        response = self.client.get(reverse('trail-list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Musala Peak')

    def test_non_owner_cannot_edit_trail(self):
        self.client.force_login(self.other_user)
        response = self.client.get(reverse('trail-edit', kwargs={'pk': self.trail.pk}))
        self.assertEqual(response.status_code, 403)
