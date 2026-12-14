import pytest


def test_list_activities(client):
    response = client.get("/activities")

    assert response.status_code == 200
    assert response.json()["Chess Club"] == {
        "description": "Play chess",
        "schedule": "Fridays",
        "max_participants": 3,
        "participants": ["michael@mergington.edu", "daniel@mergington.edu"],
    }


def test_signup_adds_participant(client):
    email = "new+student@mergington.edu"
    response = client.post("/activities/Chess%20Club/signup", params={"email": email})

    assert response.status_code == 200
    assert response.json() == {"message": f"Signed up {email} for Chess Club"}
    assert client.get("/activities").json()["Chess Club"]["participants"] == [
        "michael@mergington.edu",
        "daniel@mergington.edu",
        email,
    ]


@pytest.mark.parametrize(
    ("activity", "email", "status", "detail"),
    [
        ("Unknown", "new@mergington.edu", 404, "Activity not found"),
        ("Chess Club", "michael@mergington.edu", 400, "Student already signed up for this activity"),
        ("Full Club", "new@mergington.edu", 400, "Activity is full"),
    ],
)
def test_signup_rejects_invalid_requests(client, activity, email, status, detail):
    before = client.get("/activities").json()

    response = client.post(f"/activities/{activity}/signup", params={"email": email})

    assert response.status_code == status
    assert response.json()["detail"] == detail
    assert client.get("/activities").json() == before


def test_signup_requires_email(client):
    before = client.get("/activities").json()

    response = client.post("/activities/Chess%20Club/signup")

    assert response.status_code == 422
    assert client.get("/activities").json() == before
