"""
LEXORYS — Exemples de mocks de base de données
"""

import unittest
from unittest.mock import MagicMock, patch


class FakeCursor:
    def __init__(self, rows=None):
        self.rows = rows or []
        self.executed = []

    def execute(self, query, params=None):
        self.executed.append((query, params))

    def fetchall(self):
        return self.rows

    def fetchone(self):
        return self.rows[0] if self.rows else None

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass


class FakeConnection:
    def __init__(self, rows=None):
        self.cursor_obj = FakeCursor(rows)
        self.committed = False

    def cursor(self):
        return self.cursor_obj

    def commit(self):
        self.committed = True

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass


class TestDatabaseMocks(unittest.TestCase):
    def test_jurisdictions_query(self):
        fake_rows = [
            ("MG", "Madagascar", 50),
            ("FR", "France", 70),
            ("LU", "Luxembourg", 70)
        ]
        conn = FakeConnection(fake_rows)

        with conn.cursor() as cur:
            cur.execute("SELECT code, name, neighboring_rights_term_years FROM jurisdictions")
            results = cur.fetchall()

        self.assertEqual(len(results), 3)
        self.assertEqual(results[0][0], "MG")
        self.assertTrue(any("jurisdictions" in q for q, _ in conn.cursor_obj.executed))

    def test_audit_insert_mocked(self):
        conn = FakeConnection()
        with patch("builtins.open", MagicMock()):
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO audit_logs (action, actor, resource_id) VALUES (%s, %s, %s)",
                    ("account_erasure", "system", "user-123")
                )
            conn.commit()

        self.assertTrue(conn.committed)
        self.assertEqual(len(conn.cursor_obj.executed), 1)
        self.assertIn("audit_logs", conn.cursor_obj.executed[0][0])

    def test_quarantine_status_update(self):
        conn = FakeConnection([("pending",)])
        with conn.cursor() as cur:
            cur.execute(
                "UPDATE editorial_quarantine SET status = %s WHERE id = %s",
                ("verified", "q-456")
            )
            row = cur.fetchone()

        self.assertEqual(row[0], "pending")


if __name__ == "__main__":
    unittest.main(verbosity=2)
