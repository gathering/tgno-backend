from django.test import TestCase, override_settings

KEYCLOAK_SETTINGS = {
    "SOCIAL_AUTH_KEYCLOAK_KEY": "tgno",
    "SOCIAL_AUTH_KEYCLOAK_SECRET": "secret",
    "SOCIAL_AUTH_KEYCLOAK_PUBLIC_KEY": "public-key",
    "SOCIAL_AUTH_KEYCLOAK_AUTHORIZATION_URL": "https://keycloak.example/auth",
    "SOCIAL_AUTH_KEYCLOAK_ACCESS_TOKEN_URL": "https://keycloak.example/token",
    "AUTHENTICATION_BACKENDS": [
        "social_core.backends.keycloak.KeycloakOAuth2",
        "django.contrib.auth.backends.ModelBackend",
    ],
}


@override_settings(**KEYCLOAK_SETTINGS)
class KeycloakLoginTests(TestCase):
    """social-auth-app-django only starts a login with POST."""

    def test_login_page_posts_to_keycloak(self):
        response = self.client.get("/admin/login/")

        self.assertContains(response, 'action="/login/keycloak/" method="post"')
        self.assertContains(response, "Login using Wannabe5")

    def test_login_page_posts_to_keycloak_without_local_auth(self):
        with override_settings(DISABLE_LOCAL_AUTH=True):
            response = self.client.get("/admin/login/")

        self.assertContains(response, 'action="/login/keycloak/" method="post"')
        self.assertContains(response, "csrfmiddlewaretoken")

    def test_post_redirects_to_keycloak(self):
        response = self.client.post("/login/keycloak/")

        self.assertEqual(response.status_code, 302)
        self.assertTrue(response["Location"].startswith("https://keycloak.example/auth"))

    def test_get_does_not_start_login(self):
        response = self.client.get("/login/keycloak/")

        self.assertEqual(response.status_code, 405)
