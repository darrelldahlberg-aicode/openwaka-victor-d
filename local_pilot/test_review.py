import unittest
from review_draft import draft


class Checks(unittest.TestCase):
    def setUp(self):
        self.batch = {"tenant":"fm-near-me", "rows":[
            {"sku":"A", "sam2":"candidate", "birefnet":"candidate"},
            {"sku":"B", "sam2":"hold", "birefnet":"hold"}]}

    def call(self, cmd="sam review", user="U", team="T"):
        return draft(user,team,"U","T",cmd,self.batch)

    def test_counts(self):
        self.assertIn("Both shortlisted 1", self.call()["draft"])
        result = self.call("victor review")
        self.assertIn("Repair 1",result["draft"])
        self.assertFalse(result["publish"])

    def test_identity(self):
        for u,t in [("X","T"),("U","X")]:
            with self.assertRaises(PermissionError):
                self.call(user=u,team=t)

    def test_unknown(self):
        with self.assertRaises(ValueError):
            self.call("publish")

    def test_cross_client(self):
        self.batch["tenant"] = "another"
        with self.assertRaises(ValueError):
            self.call()

    def test_duplicate(self):
        self.batch["rows"] *= 2
        with self.assertRaises(ValueError):
            self.call()

    def test_missing(self):
        del self.batch["rows"][0]["birefnet"]
        with self.assertRaises(ValueError):
            self.call()


if __name__ == "__main__":
    unittest.main()
