from datetime import datetime, timezone, timedelta
import json
import unittest
from check_readback import compare, unique_object


class Readback(unittest.TestCase):
    def setUp(self):
        self.now = datetime(2026, 5, 2, tzinfo=timezone.utc)
        self.plan = dict(report_id="R1", version="2", scope="reader-online",
                         files={"index.html": "a"*64, "page.css": "b"*64})
        self.receipt = dict(self.plan, checked_at="2026-05-01T00:00:00Z", evidence="full-body")

    def test_boundary_and_expiry_preserve_time(self):
        self.assertTrue(compare(self.plan, self.receipt, 24, self.now)["matches"])
        result = compare(self.plan, self.receipt, 24, self.now + timedelta(microseconds=1))
        self.assertFalse(result["matches"])
        self.assertEqual(["expired"], result["issues"])
        self.assertEqual(self.receipt["checked_at"], result["checked_at"])

    def test_identity_scope_or_future(self):
        for key, value in [("version", "3"), ("report_id", "R2"), ("scope", "local"),
                           ("checked_at", "2026-05-03T00:00:00Z")]:
            with self.subTest(key=key):
                result = compare(self.plan, {**self.receipt, key: value}, 24, self.now)
                self.assertFalse(result["matches"])
                self.assertEqual(["future_time" if key == "checked_at" else key], result["issues"])

    def test_each_file_difference_blocks_match(self):
        for key, files in [("missing", {"index.html": "a"*64}),
                           ("extra", {**self.plan["files"], "other": "c"*64}),
                           ("changed", {**self.plan["files"], "page.css": "d"*64})]:
            with self.subTest(key=key):
                result = compare(self.plan, dict(self.receipt, files=files), 24, self.now)
                self.assertFalse(result["matches"])
                self.assertEqual(1, len(result[key]))

    def test_invalid_or_partial_evidence(self):
        for changes in [dict(files={}), dict(files={"a": "bad"}), dict(checked_at="2026-01-01"),
                        dict(status="partial"), dict(evidence="HEAD"), dict(version=None)]:
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                compare(self.plan, {**self.receipt, **changes}, 24, self.now)
        with self.assertRaises(ValueError):
            compare(self.plan, self.receipt, 0, self.now)

    def test_duplicate_keys_are_rejected(self):
        with self.assertRaises(ValueError):
            json.loads('{"files":{"index":"a","index":"b"}}', object_pairs_hook=unique_object)
