from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class MemberLoginRedirectTests(TestCase):
    def test_login_redirects_to_dashboard_even_with_next_parameter(self):
        user = get_user_model().objects.create_user(
            username='technova-member',
            password='test-password'
        )

        response = self.client.post(
            f"{reverse('login')}?next=/",
            {'username': user.username, 'password': 'test-password'}
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(response['Location'], reverse('member_dashboard'))
