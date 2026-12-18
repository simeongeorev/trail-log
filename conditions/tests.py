from datetime import date, timedelta
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from parks.models import NationalPark
from trails.models import Trail
from .forms import TrailReviewForm
from .models import ConditionReport

UserModel = get_user_model()


class ConditionAndReviewTests(TestCase):
    def setUp(self):
        self.author = UserModel.objects.create_user(username='author', password='Password123!')
        self.other = UserModel.objects.create_user(username='other', password='Password123!')
        self.park = NationalPark.objects.create(name='Pirin', region='South-West')
        self.trail = Trail.objects.create(
            name='Vihren',
            distance_km=9.0,
            elevation_gain_m=1000,
            elevation_loss_m=1000,
            park=self.park,
            created_by=self.author,
        )
        self.report = ConditionReport.objects.create(
            trail=self.trail,
            author=self.author,
            status='caution',
            notes='Snow patches near summit.',
        )

    def test_review_form_rejects_future_hike_date(self):
        tomorrow = date.today() + timedelta(days=1)
        form = TrailReviewForm(data={
            'rating': 5,
            'comment': 'Great views!',
            'hiked_on': tomorrow,
        })
        self.assertFalse(form.is_valid())
        self.assertIn('hiked_on', form.errors)

    def test_anonymous_user_redirected_from_condition_create(self):
        url = reverse('condition-create', kwargs={'trail_pk': self.trail.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)

    def test_author_can_create_condition_report(self):
        self.client.force_login(self.author)
        url = reverse('condition-create', kwargs={'trail_pk': self.trail.pk})
        response = self.client.post(url, {'status': 'open', 'notes': 'Dry and clear.'})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(ConditionReport.objects.count(), 2)

    def test_other_user_cannot_delete_condition_report(self):
        self.client.force_login(self.other)
        url = reverse('condition-delete', kwargs={'pk': self.report.pk})
        response = self.client.post(url)
        self.assertEqual(response.status_code, 403)