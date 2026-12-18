from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from parks.models import NationalPark
from trails.models import Trail

UserModel = get_user_model()


class TrailAPITests(APITestCase):
    def setUp(self):
        self.user = UserModel.objects.create_user(username='apiuser', password='Password123!')
        self.park = NationalPark.objects.create(name='Vitosha', region='Sofia')
        self.trail = Trail.objects.create(
            name='Cherni Vrah',
            distance_km=11.0,
            elevation_gain_m=600,
            elevation_loss_m=600,
            park=self.park,
            created_by=self.user,
        )

    def test_trail_list_api_returns_200(self):
        response = self.client.get(reverse('api-trail-list'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_anonymous_user_cannot_post_condition_via_api(self):
        url = reverse('api-condition-list', kwargs={'trail_pk': self.trail.pk})
        response = self.client.post(url, {'status': 'open', 'notes': 'Clear'})
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)