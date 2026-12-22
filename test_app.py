import unittest
import app

class Tests(unittest.TestCase):
    def test_idempotent_post(self):
        rows = app.post([],"evt-1",1250)
        rows = app.post(rows,"evt-1",1250)
        rows = app.post(rows,"evt-2",-200)
        self.assertEqual(len(rows),2)
        self.assertEqual(app.balance(rows),1050)

if __name__ == "__main__":
    unittest.main()
