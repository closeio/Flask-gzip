import gzip
import unittest

from flask import Flask

from flask_gzip import Gzip


BODY = b"Compressible response. " * 50


class GzipTest(unittest.TestCase):
    def setUp(self):
        app = Flask(__name__)
        Gzip(app)
        app.add_url_rule("/", view_func=lambda: BODY)
        self.client = app.test_client()

    def test_compresses_response_when_client_accepts_gzip(self):
        response = self.client.get("/", headers={"Accept-Encoding": "gzip"})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.headers["Content-Encoding"], "gzip")
        self.assertEqual(response.content_length, len(response.data))
        self.assertEqual(gzip.decompress(response.data), BODY)

    def test_leaves_response_uncompressed_without_accept_encoding(self):
        response = self.client.get("/")

        self.assertNotIn("Content-Encoding", response.headers)
        self.assertEqual(response.data, BODY)
