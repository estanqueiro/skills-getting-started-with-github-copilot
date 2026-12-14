import pytest


def test_unregister_removes_only_the_selected_participant(client):
    response = client.delete(
        "/activities/Chess%20Club/signup",
        params={"email": "michael@mergington.edu"},
    )

    assert response.status_code == 200
    assert client.get("/activities").json()["Chess Club"]["participants"] == [
        "daniel@mergington.edu"
    ]
    assert client.post(
        "/activities/Chess%20Club/signup",
        params={"email": "michael@mergington.edu"},
    ).status_code == 200


@pytest.mark.parametrize(
    ("activity", "email", "detail"),
    [
        ("Unknown", "michael@mergington.edu", "Activity not found"),
        ("Chess Club", "unknown@mergington.edu", "Student is not signed up for this activity"),
    ],
)
def test_unregister_rejects_unknown_activity_or_participant(client, activity, email, detail):
    before = client.get("/activities").json()

    response = client.delete(f"/activities/{activity}/signup", params={"email": email})

    assert response.status_code == 404
    assert response.json()["detail"] == detail
    assert client.get("/activities").json() == before
