"""
Account API Service Test Suite
"""

import os
import logging
from unittest import TestCase

from tests.factories import AccountFactory
from service.common import status
from service import talisman
from service.models import db, Account, init_db
from service.routes import app

DATABASE_URI = os.getenv(
    "DATABASE_URI",
    "postgresql://postgres:postgres@localhost:5432/postgres"
)

BASE_URL = "/accounts"
HTTPS_ENVIRON = {'wsgi.url_scheme': 'https'}


class TestAccountService(TestCase):
    """Account Service Tests"""

    @classmethod
    def setUpClass(cls):
        app.config["TESTING"] = True
        app.config["DEBUG"] = False
        app.config["SQLALCHEMY_DATABASE_URI"] = DATABASE_URI
        app.logger.setLevel(logging.CRITICAL)
        talisman.force_https = False
        init_db(app)

    def setUp(self):
        db.session.query(Account).delete()
        db.session.commit()
        self.client = app.test_client()

    def tearDown(self):
        db.session.remove()

    def _create_accounts(self, count):
        accounts = []

        for _ in range(count):
            account = AccountFactory()
            response = self.client.post(
                BASE_URL,
                json=account.serialize()
            )

            self.assertEqual(
                response.status_code,
                status.HTTP_201_CREATED
            )

            new_account = response.get_json()
            account.id = new_account["id"]
            accounts.append(account)

        return accounts

    def test_index(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_health(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.get_json()["status"], "OK")

    def test_create_account(self):
        account = AccountFactory()

        response = self.client.post(
            BASE_URL,
            json=account.serialize(),
            content_type="application/json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

        self.assertIsNotNone(response.headers.get("Location"))

        data = response.get_json()
        self.assertEqual(data["name"], account.name)
        self.assertEqual(data["email"], account.email)
        self.assertEqual(data["address"], account.address)
        self.assertEqual(data["phone_number"], account.phone_number)

    def test_bad_request(self):
        response = self.client.post(
            BASE_URL,
            json={"name": "not enough data"}
        )
        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

    def test_unsupported_media_type(self):
        account = AccountFactory()

        response = self.client.post(
            BASE_URL,
            data=account.serialize(),
            content_type="text/plain"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_415_UNSUPPORTED_MEDIA_TYPE
        )

    def test_list_accounts(self):
        self._create_accounts(3)

        response = self.client.get(BASE_URL)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.get_json()), 3)

    def test_list_empty_accounts(self):
        response = self.client.get(BASE_URL)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.get_json(), [])

    def test_get_account(self):
        account = self._create_accounts(1)[0]

        response = self.client.get(
            f"{BASE_URL}/{account.id}"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        data = response.get_json()
        self.assertEqual(data["id"], account.id)
        self.assertEqual(data["name"], account.name)
        self.assertEqual(data["email"], account.email)

    def test_get_account_not_found(self):
        response = self.client.get(f"{BASE_URL}/0")

        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND
        )

    def test_update_account(self):
        account = self._create_accounts(1)[0]

        updated_data = account.serialize()
        updated_data["phone_number"] = "555-1111"

        response = self.client.put(
            f"{BASE_URL}/{account.id}",
            json=updated_data
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(
            response.get_json()["phone_number"],
            "555-1111"
        )

    def test_update_account_not_found(self):
        response = self.client.put(
            f"{BASE_URL}/0",
            json={
                "name": "John Doe",
                "email": "john@doe.com",
                "address": "123 Main St.",
                "phone_number": "555-1212"
            }
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND
        )

    def test_delete_account(self):
        account = self._create_accounts(1)[0]

        response = self.client.delete(
            f"{BASE_URL}/{account.id}"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_204_NO_CONTENT
        )

        response = self.client.get(
            f"{BASE_URL}/{account.id}"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND
        )

    def test_delete_account_not_found(self):
        response = self.client.delete(f"{BASE_URL}/0")

        self.assertEqual(
            response.status_code,
            status.HTTP_204_NO_CONTENT
        )

    def test_security_headers(self):
        """It should return security headers"""
        response = self.client.get(
            '/',
            environ_overrides=HTTPS_ENVIRON
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        headers = {
            'X-Frame-Options': 'SAMEORIGIN',
            'X-Content-Type-Options': 'nosniff',
            'Content-Security-Policy': "default-src 'self'; object-src 'none'",
            'Referrer-Policy': 'strict-origin-when-cross-origin'
        }

        for key, value in headers.items():
            self.assertEqual(response.headers.get(key), value)

    def test_cors_security(self):
        """It should return a CORS header"""
        response = self.client.get(
            '/',
            environ_overrides=HTTPS_ENVIRON
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(
            response.headers.get('Access-Control-Allow-Origin'),
            '*'
        )
