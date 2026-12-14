import unittest
from copy import deepcopy

from fastapi.testclient import TestClient

from src.app import activities, app


class UnregisterTests(unittest.TestCase):
    def setUp(self):
        self.original_activities = deepcopy(activities)
        self.client = TestClient(app)

    def tearDown(self):
        activities.clear()
        activities.update(self.original_activities)

    def test_unregister_removes_only_the_selected_participant(self):
        response = self.client.delete(
            "/activities/Chess%20Club/signup",
            params={"email": "michael@mergington.edu"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            self.client.get("/activities").json()["Chess Club"]["participants"],
            ["daniel@mergington.edu"],
        )
        self.assertEqual(
            self.client.post(
                "/activities/Chess%20Club/signup",
                params={"email": "michael@mergington.edu"},
            ).status_code,
            200,
        )

    def test_unknown_activity_or_participant_is_not_removed(self):
        for activity, email in [
            ("Unknown", "michael@mergington.edu"),
            ("Chess Club", "unknown@mergington.edu"),
        ]:
            with self.subTest(activity=activity, email=email):
                response = self.client.delete(
                    f"/activities/{activity}/signup", params={"email": email}
                )
                self.assertEqual(response.status_code, 404)
                self.assertEqual(activities, self.original_activities)


if __name__ == "__main__":
    unittest.main()
