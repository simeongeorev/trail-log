from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

UserModel = get_user_model()


class AccountFlowTests(TestCase):
    def test_user_can_register_with_custom_fields(self):
        response = self.client.post(reverse('register'), {
            'username': 'newhiker',
            'email': 'hiker@example.com',
            'home_region': 'Sofia',
            'bio': 'Weekend hiker',
            'password1': 'StrongPass123!',
            'password2': 'StrongPass123!',
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(UserModel.objects.filter(username='newhiker', home_region='Sofia').exists())

    def test_user_can_log_in(self):
        UserModel.objects.create_user(username='loginuser', password='StrongPass123!')
        response = self.client.post(reverse('login'), {
            'username': 'loginuser',
            'password': 'StrongPass123!',
        })
        self.assertEqual(response.status_code, 302)