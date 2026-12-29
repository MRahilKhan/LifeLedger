def test_home_endpoint(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to LifeLedger!",
        "status": "Running successfully"
    }


def test_database_connection(client):
    response = client.get("/db-check")

    assert response.status_code == 200
    assert response.json()["database_test"] == 1


def test_user_registration(client):
    response = client.post(
        "/auth/register",
        json={
            "full_name": "Test User",
            "email": "pytest@example.com",
            "password": "TestPassword123!"
        }
    )

    assert response.status_code == 201
    assert response.json()["email"] == "pytest@example.com"
    assert "password" not in response.json()
    assert "password_hash" not in response.json()


def test_user_login(client):
    client.post(
        "/auth/register",
        json={
            "full_name": "Login Test User",
            "email": "login@example.com",
            "password": "TestPassword123!"
        }
    )

    response = client.post(
        "/auth/login",
        json={
            "email": "login@example.com",
            "password": "TestPassword123!"
        }
    )

    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"


def test_authenticated_user_profile(client):
    client.post(
        "/auth/register",
        json={
            "full_name": "Profile Test User",
            "email": "profile@example.com",
            "password": "TestPassword123!"
        }
    )

    login_response = client.post(
        "/auth/login",
        json={
            "email": "profile@example.com",
            "password": "TestPassword123!"
        }
    )

    token = login_response.json()["access_token"]

    response = client.get(
        "/auth/me",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200
    assert response.json()["email"] == "profile@example.com"


def test_unauthorized_user_cannot_access_profile(client):
    response = client.get("/auth/me")

    assert response.status_code == 401
    assert response.json()["detail"] == "Not authenticated"


def test_create_document(client):
    # Register user
    client.post(
        "/auth/register",
        json={
            "full_name": "Document Test User",
            "email": "document@example.com",
            "password": "TestPassword123!"
        }
    )

    # Login user
    login_response = client.post(
        "/auth/login",
        json={
            "email": "document@example.com",
            "password": "TestPassword123!"
        }
    )

    token = login_response.json()["access_token"]

    # Create document
    response = client.post(
        "/documents",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "name": "My Aadhaar Card",
            "issuer": "UIDAI",
            "issue_date": "2020-01-15",
            "expiry_date": None,
            "notes": "Personal identity document"
        }
    )

    assert response.status_code == 200
    assert response.json()["document"]["name"] == "My Aadhaar Card"
    assert response.json()["document"]["user_id"] > 0


def test_get_documents(client):
    # Register user
    client.post(
        "/auth/register",
        json={
            "full_name": "Get Document User",
            "email": "getdoc@example.com",
            "password": "TestPassword123!"
        }
    )

    # Login user
    login_response = client.post(
        "/auth/login",
        json={
            "email": "getdoc@example.com",
            "password": "TestPassword123!"
        }
    )

    token = login_response.json()["access_token"]

    headers = {"Authorization": f"Bearer {token}"}

    # Create document
    client.post(
        "/documents",
        headers=headers,
        json={
            "name": "PAN Card",
            "issuer": "Income Tax Department",
            "issue_date": "2021-05-10",
            "expiry_date": None,
            "notes": "Personal PAN document"
        }
    )

    # Retrieve documents
    response = client.get(
        "/items",
        headers=headers
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "PAN Card"

def test_document_expiry_status(client):
    from datetime import date, timedelta

    client.post(
        "/auth/register",
        json={
            "full_name": "Expiry Status User",
            "email": "expirystatus@example.com",
            "password": "TestPassword123!"
        }
    )

    login_response = client.post(
        "/auth/login",
        json={
            "email": "expirystatus@example.com",
            "password": "TestPassword123!"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    today = date.today()

    documents = [
        {
            "name": "Expired Document",
            "expiry_date": (today - timedelta(days=1)).isoformat(),
            "expected_status": "Expired"
        },
        {
            "name": "Expiring Today",
            "expiry_date": today.isoformat(),
            "expected_status": "Expiring Soon"
        },
        {
            "name": "Expiring Soon Document",
            "expiry_date": (today + timedelta(days=15)).isoformat(),
            "expected_status": "Expiring Soon"
        },
        {
            "name": "Expiring In 30 Days",
            "expiry_date": (today + timedelta(days=30)).isoformat(),
            "expected_status": "Expiring Soon"
        },
        {
            "name": "Expiring In 31 Days",
            "expiry_date": (today + timedelta(days=31)).isoformat(),
            "expected_status": "Active"
        },
        {
            "name": "Active Document",
            "expiry_date": (today + timedelta(days=60)).isoformat(),
            "expected_status": "Active"
        },
        {
            "name": "No Expiry Document",
            "expiry_date": None,
            "expected_status": "No Expiry"
        }
    ]

    for document in documents:
        create_response = client.post(
    "/documents",
    headers=headers,
    json={
        "name": document["name"],
        "expiry_date": document["expiry_date"]
    }
)

    assert create_response.status_code == 200

    response = client.get("/items", headers=headers)

    assert response.status_code == 200

    result = {
        document["name"]: document["expiry_status"]
        for document in response.json()
    }

    for document in documents:
        assert result[document["name"]] == document["expected_status"]

def test_update_document(client):
    client.post(
        "/auth/register",
        json={
            "full_name": "Update Test User",
            "email": "update@example.com",
            "password": "TestPassword123!"
        }
    )

    login_response = client.post(
        "/auth/login",
        json={
            "email": "update@example.com",
            "password": "TestPassword123!"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    create_response = client.post(
        "/documents",
        headers=headers,
        json={
            "name": "Old Document Name",
            "issuer": "Old Issuer"
        }
    )

    document_id = create_response.json()["document"]["id"]

    response = client.patch(
        f"/documents/{document_id}",
        headers=headers,
        json={
            "name": "Updated Document Name",
            "issuer": "New Issuer"
        }
    )

    assert response.status_code == 200
    assert response.json()["document"]["name"] == "Updated Document Name"
    assert response.json()["document"]["issuer"] == "New Issuer"


def test_delete_document(client):
    # Register user
    client.post(
        "/auth/register",
        json={
            "full_name": "Delete Test User",
            "email": "delete@example.com",
            "password": "TestPassword123!"
        }
    )

    # Login user
    login_response = client.post(
        "/auth/login",
        json={
            "email": "delete@example.com",
            "password": "TestPassword123!"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Create document
    create_response = client.post(
        "/documents",
        headers=headers,
        json={
            "name": "Document To Delete",
            "issuer": "Test Issuer"
        }
    )

    document_id = create_response.json()["document"]["id"]

    # Delete document
    response = client.delete(
        f"/documents/{document_id}",
        headers=headers
    )

    assert response.status_code == 200
    assert response.json()["deleted_document_id"] == document_id

    # Verify document no longer exists
    get_response = client.get(
        "/items",
        headers=headers
    )

    assert len(get_response.json()) == 0


def test_create_category(client):
    # Register user
    client.post(
        "/auth/register",
        json={
            "full_name": "Category Test User",
            "email": "category@example.com",
            "password": "TestPassword123!"
        }
    )

    # Login user
    login_response = client.post(
        "/auth/login",
        json={
            "email": "category@example.com",
            "password": "TestPassword123!"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Create category
    response = client.post(
        "/categories",
        headers=headers,
        json={
            "name": "Identity Documents",
            "description": "Personal identity related documents"
        }
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Identity Documents"
    assert response.json()["user_id"] > 0

def test_create_category_with_empty_name(client):
    client.post(
        "/auth/register",
        json={
            "full_name": "Empty Category Name User",
            "email": "emptycategoryname@example.com",
            "password": "TestPassword123!"
        }
    )

    login_response = client.post(
        "/auth/login",
        json={
            "email": "emptycategoryname@example.com",
            "password": "TestPassword123!"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    for name in ["", "   "]:
        response = client.post(
            "/categories",
            headers=headers,
            json={"name": name}
        )

        assert response.status_code == 422


def test_get_categories(client):
    # Register user
    client.post(
        "/auth/register",
        json={
            "full_name": "Get Category User",
            "email": "getcategory@example.com",
            "password": "TestPassword123!"
        }
    )

    # Login user
    login_response = client.post(
        "/auth/login",
        json={
            "email": "getcategory@example.com",
            "password": "TestPassword123!"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Create category
    client.post(
        "/categories",
        headers=headers,
        json={
            "name": "Insurance",
            "description": "Insurance-related documents"
        }
    )

    # Retrieve categories
    response = client.get(
        "/categories",
        headers=headers
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "Insurance"


def test_update_category(client):
    client.post(
        "/auth/register",
        json={
            "full_name": "Update Category User",
            "email": "updatecategory@example.com",
            "password": "TestPassword123!"
        }
    )

    login_response = client.post(
        "/auth/login",
        json={
            "email": "updatecategory@example.com",
            "password": "TestPassword123!"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    create_response = client.post(
        "/categories",
        headers=headers,
        json={
            "name": "Old Category",
            "description": "Old description"
        }
    )

    category_id = create_response.json()["id"]

    response = client.patch(
        f"/categories/{category_id}",
        headers=headers,
        json={
            "name": "Updated Category",
            "description": "Updated description"
        }
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Updated Category"
    assert response.json()["description"] == "Updated description"


def test_delete_category(client):
    # Register user
    client.post(
        "/auth/register",
        json={
            "full_name": "Delete Category User",
            "email": "deletecategory@example.com",
            "password": "TestPassword123!"
        }
    )

    # Login user
    login_response = client.post(
        "/auth/login",
        json={
            "email": "deletecategory@example.com",
            "password": "TestPassword123!"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Create category
    create_response = client.post(
        "/categories",
        headers=headers,
        json={
            "name": "Category To Delete",
            "description": "Temporary category"
        }
    )

    category_id = create_response.json()["id"]

    # Delete category
    response = client.delete(
        f"/categories/{category_id}",
        headers=headers
    )

    assert response.status_code == 200
    assert response.json()["deleted_category_id"] == category_id

    # Verify category no longer exists
    get_response = client.get(
        "/categories",
        headers=headers
    )

    assert len(get_response.json()) == 0


def test_user_cannot_see_other_users_categories(client):
    # Register User A
    client.post(
        "/auth/register",
        json={
            "full_name": "User A",
            "email": "usera@example.com",
            "password": "TestPassword123!"
        }
    )

    # Login User A
    login_a = client.post(
        "/auth/login",
        json={
            "email": "usera@example.com",
            "password": "TestPassword123!"
        }
    )

    headers_a = {
        "Authorization": f"Bearer {login_a.json()['access_token']}"
    }

    # User A creates a category
    client.post(
        "/categories",
        headers=headers_a,
        json={
            "name": "Personal Documents",
            "description": "User A private category"
        }
    )

    # Register User B
    client.post(
        "/auth/register",
        json={
            "full_name": "User B",
            "email": "userb@example.com",
            "password": "TestPassword123!"
        }
    )

    # Login User B
    login_b = client.post(
        "/auth/login",
        json={
            "email": "userb@example.com",
            "password": "TestPassword123!"
        }
    )

    headers_b = {
        "Authorization": f"Bearer {login_b.json()['access_token']}"
    }

    # User B retrieves their categories
    response = client.get(
        "/categories",
        headers=headers_b
    )

    assert response.status_code == 200
    assert len(response.json()) == 0


def test_user_cannot_see_other_users_documents(client):
    # Register User A
    client.post(
        "/auth/register",
        json={
            "full_name": "Document User A",
            "email": "docusera@example.com",
            "password": "TestPassword123!"
        }
    )

    # Login User A
    login_a = client.post(
        "/auth/login",
        json={
            "email": "docusera@example.com",
            "password": "TestPassword123!"
        }
    )

    headers_a = {
        "Authorization": f"Bearer {login_a.json()['access_token']}"
    }

    # User A creates a document
    client.post(
        "/documents",
        headers=headers_a,
        json={
            "name": "Private PAN Card",
            "issuer": "Income Tax Department"
        }
    )

    # Register User B
    client.post(
        "/auth/register",
        json={
            "full_name": "Document User B",
            "email": "docuserb@example.com",
            "password": "TestPassword123!"
        }
    )

    # Login User B
    login_b = client.post(
        "/auth/login",
        json={
            "email": "docuserb@example.com",
            "password": "TestPassword123!"
        }
    )

    headers_b = {
        "Authorization": f"Bearer {login_b.json()['access_token']}"
    }

    # User B retrieves documents
    response = client.get(
        "/items",
        headers=headers_b
    )

    assert response.status_code == 200
    assert len(response.json()) == 0


def test_user_cannot_update_other_users_document(client):
    # Register User A
    client.post(
        "/auth/register",
        json={
            "full_name": "Owner User",
            "email": "owner@example.com",
            "password": "TestPassword123!"
        }
    )

    login_a = client.post(
        "/auth/login",
        json={
            "email": "owner@example.com",
            "password": "TestPassword123!"
        }
    )

    headers_a = {
        "Authorization": f"Bearer {login_a.json()['access_token']}"
    }

    # User A creates a document
    create_response = client.post(
        "/documents",
        headers=headers_a,
        json={"name": "Private PAN Card"}
    )

    document_id = create_response.json()["document"]["id"]

    # Register User B
    client.post(
        "/auth/register",
        json={
            "full_name": "Other User",
            "email": "other@example.com",
            "password": "TestPassword123!"
        }
    )

    login_b = client.post(
        "/auth/login",
        json={
            "email": "other@example.com",
            "password": "TestPassword123!"
        }
    )

    headers_b = {
        "Authorization": f"Bearer {login_b.json()['access_token']}"
    }

    # User B attempts to update User A's document
    response = client.patch(
        f"/documents/{document_id}",
        headers=headers_b,
        json={"name": "Hacked Document"}
    )

    assert response.status_code == 404


def test_user_cannot_delete_other_users_document(client):
    # Register User A
    client.post(
        "/auth/register",
        json={
            "full_name": "Document Owner",
            "email": "deleteowner@example.com",
            "password": "TestPassword123!"
        }
    )

    login_a = client.post(
        "/auth/login",
        json={
            "email": "deleteowner@example.com",
            "password": "TestPassword123!"
        }
    )

    headers_a = {
        "Authorization": f"Bearer {login_a.json()['access_token']}"
    }

    # User A creates a document
    create_response = client.post(
        "/documents",
        headers=headers_a,
        json={"name": "User A Private Document"}
    )

    document_id = create_response.json()["document"]["id"]

    # Register User B
    client.post(
        "/auth/register",
        json={
            "full_name": "Document Stranger",
            "email": "deletestranger@example.com",
            "password": "TestPassword123!"
        }
    )

    login_b = client.post(
        "/auth/login",
        json={
            "email": "deletestranger@example.com",
            "password": "TestPassword123!"
        }
    )

    headers_b = {
        "Authorization": f"Bearer {login_b.json()['access_token']}"
    }

    # User B attempts to delete User A's document
    response = client.delete(
        f"/documents/{document_id}",
        headers=headers_b
    )

    assert response.status_code == 404


def test_user_cannot_update_other_users_category(client):
    # Register User A
    client.post(
        "/auth/register",
        json={
            "full_name": "Category Owner",
            "email": "categoryowner@example.com",
            "password": "TestPassword123!"
        }
    )

    login_a = client.post(
        "/auth/login",
        json={
            "email": "categoryowner@example.com",
            "password": "TestPassword123!"
        }
    )

    headers_a = {
        "Authorization": f"Bearer {login_a.json()['access_token']}"
    }

    # User A creates a category
    create_response = client.post(
        "/categories",
        headers=headers_a,
        json={"name": "Private Category"}
    )

    category_id = create_response.json()["id"]

    # Register User B
    client.post(
        "/auth/register",
        json={
            "full_name": "Another Category User",
            "email": "anothercategory@example.com",
            "password": "TestPassword123!"
        }
    )

    login_b = client.post(
        "/auth/login",
        json={
            "email": "anothercategory@example.com",
            "password": "TestPassword123!"
        }
    )

    headers_b = {
        "Authorization": f"Bearer {login_b.json()['access_token']}"
    }

    # User B attempts to update User A's category
    response = client.patch(
        f"/categories/{category_id}",
        headers=headers_b,
        json={"name": "Hacked Category"}
    )

    assert response.status_code == 404


def test_user_cannot_delete_other_users_category(client):
    # Register User A
    client.post(
        "/auth/register",
        json={
            "full_name": "Category Owner",
            "email": "categorydeleteowner@example.com",
            "password": "TestPassword123!"
        }
    )

    login_a = client.post(
        "/auth/login",
        json={
            "email": "categorydeleteowner@example.com",
            "password": "TestPassword123!"
        }
    )

    headers_a = {
        "Authorization": f"Bearer {login_a.json()['access_token']}"
    }

    # User A creates a category
    create_response = client.post(
        "/categories",
        headers=headers_a,
        json={"name": "User A Private Category"}
    )

    category_id = create_response.json()["id"]

    # Register User B
    client.post(
        "/auth/register",
        json={
            "full_name": "Another User",
            "email": "categorydeleteuserb@example.com",
            "password": "TestPassword123!"
        }
    )

    login_b = client.post(
        "/auth/login",
        json={
            "email": "categorydeleteuserb@example.com",
            "password": "TestPassword123!"
        }
    )

    headers_b = {
        "Authorization": f"Bearer {login_b.json()['access_token']}"
    }

    # User B attempts to delete User A's category
    response = client.delete(
        f"/categories/{category_id}",
        headers=headers_b
    )

    assert response.status_code == 404


def test_invalid_token_cannot_access_profile(client):
    response = client.get(
        "/auth/me",
        headers={
            "Authorization": "Bearer invalid.fake.token"
        }
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid or expired token"


def test_invalid_user_id_in_token(client):
    from app.core.security import create_access_token

    token = create_access_token({"sub": "abc"})

    response = client.get(
        "/auth/me",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid authentication token"


def test_token_for_nonexistent_user(client):
    from app.core.security import create_access_token

    token = create_access_token({"sub": "99999999"})

    response = client.get(
        "/auth/me",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "User not found"


def test_get_db_closes_session(monkeypatch):
    from app.database import dependencies

    class FakeDB:
        closed = False

        def close(self):
            self.closed = True

    fake_db = FakeDB()

    monkeypatch.setattr(
        dependencies,
        "SessionLocal",
        lambda: fake_db
    )

    db_generator = dependencies.get_db()

    db = next(db_generator)

    assert db is fake_db
    assert fake_db.closed is False

    try:
        next(db_generator)
    except StopIteration:
        pass

    assert fake_db.closed is True


def test_create_document_with_invalid_category(client):
    # Register user
    client.post(
        "/auth/register",
        json={
            "full_name": "Invalid Category User",
            "email": "invalidcategory@example.com",
            "password": "TestPassword123!"
        }
    )

    # Login user
    login_response = client.post(
        "/auth/login",
        json={
            "email": "invalidcategory@example.com",
            "password": "TestPassword123!"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Create document with non-existent category
    response = client.post(
        "/documents",
        headers=headers,
        json={
            "name": "PAN Card",
            "category_id": 999999
        }
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Category not found for this user"

def test_create_document_with_empty_name(client):
    client.post(
        "/auth/register",
        json={
            "full_name": "Empty Document Name User",
            "email": "emptydocname@example.com",
            "password": "TestPassword123!"
        }
    )

    login_response = client.post(
        "/auth/login",
        json={
            "email": "emptydocname@example.com",
            "password": "TestPassword123!"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    for name in ["", "   "]:
        response = client.post(
            "/documents",
            headers=headers,
            json={"name": name}
        )

        assert response.status_code == 422

def test_update_document_with_empty_data(client):
    # Register user
    client.post(
        "/auth/register",
        json={
            "full_name": "Empty Update User",
            "email": "emptyupdate@example.com",
            "password": "TestPassword123!"
        }
    )

    # Login user
    login_response = client.post(
        "/auth/login",
        json={
            "email": "emptyupdate@example.com",
            "password": "TestPassword123!"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Create document
    create_response = client.post(
        "/documents",
        headers=headers,
        json={"name": "PAN Card"}
    )

    document_id = create_response.json()["document"]["id"]

    # Send empty update
    response = client.patch(
        f"/documents/{document_id}",
        headers=headers,
        json={}
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "No fields provided for update"


def test_update_document_with_empty_name(client):
    client.post(
        "/auth/register",
        json={
            "full_name": "Empty Name User",
            "email": "emptyname@example.com",
            "password": "TestPassword123!"
        }
    )

    login_response = client.post(
        "/auth/login",
        json={
            "email": "emptyname@example.com",
            "password": "TestPassword123!"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    create_response = client.post(
        "/documents",
        headers=headers,
        json={"name": "PAN Card"}
    )

    document_id = create_response.json()["document"]["id"]

    response = client.patch(
        f"/documents/{document_id}",
        headers=headers,
        json={"name": "   "}
    )

    assert response.status_code == 422
    assert response.json()["detail"] == "Document name cannot be empty"


def test_update_document_with_invalid_category(client):
    client.post(
        "/auth/register",
        json={
            "full_name": "Invalid Category User",
            "email": "invalidcategory@example.com",
            "password": "TestPassword123!"
        }
    )

    login_response = client.post(
        "/auth/login",
        json={
            "email": "invalidcategory@example.com",
            "password": "TestPassword123!"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    create_response = client.post(
        "/documents",
        headers=headers,
        json={"name": "PAN Card"}
    )

    document_id = create_response.json()["document"]["id"]

    response = client.patch(
        f"/documents/{document_id}",
        headers=headers,
        json={"category_id": 999999}
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Category not found for this user"


def test_create_document_with_invalid_dates(client):
    client.post(
        "/auth/register",
        json={
            "full_name": "Invalid Date User",
            "email": "invaliddate@example.com",
            "password": "TestPassword123!"
        }
    )

    login_response = client.post(
        "/auth/login",
        json={
            "email": "invaliddate@example.com",
            "password": "TestPassword123!"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    response = client.post(
        "/documents",
        headers=headers,
        json={
            "name": "PAN Card",
            "issue_date": "2026-01-10",
            "expiry_date": "2026-01-09"
        }
    )

    assert response.status_code == 422


def test_update_document_with_invalid_dates(client):
    client.post(
        "/auth/register",
        json={
            "full_name": "Update Date User",
            "email": "updatedate@example.com",
            "password": "TestPassword123!"
        }
    )

    login_response = client.post(
        "/auth/login",
        json={
            "email": "updatedate@example.com",
            "password": "TestPassword123!"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    create_response = client.post(
        "/documents",
        headers=headers,
        json={
            "name": "PAN Card",
            "issue_date": "2026-01-10"
        }
    )

    document_id = create_response.json()["document"]["id"]

    response = client.patch(
        f"/documents/{document_id}",
        headers=headers,
        json={"expiry_date": "2026-01-09"}
    )

    assert response.status_code == 422
    assert response.json()["detail"] == "Expiry date must be after issue date"


def test_register_with_existing_email(client):
    user_data = {
        "full_name": "Duplicate User",
        "email": "duplicate@example.com",
        "password": "TestPassword123!"
    }

    first_response = client.post("/auth/register", json=user_data)
    second_response = client.post("/auth/register", json=user_data)

    assert first_response.status_code == 201
    assert second_response.status_code == 409
    assert second_response.json()["detail"] == "Email already registered"


def test_login_with_nonexistent_email(client):
    response = client.post(
        "/auth/login",
        json={
            "email": "unknown@example.com",
            "password": "TestPassword123!"
        }
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password"


def test_login_with_wrong_password(client):
    client.post(
        "/auth/register",
        json={
            "full_name": "Wrong Password User",
            "email": "wrongpassword@example.com",
            "password": "CorrectPassword123!"
        }
    )

    response = client.post(
        "/auth/login",
        json={
            "email": "wrongpassword@example.com",
            "password": "WrongPassword123!"
        }
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password"


def test_create_duplicate_category(client):
    client.post(
        "/auth/register",
        json={
            "full_name": "Duplicate Category User",
            "email": "duplicatecat@example.com",
            "password": "TestPassword123!"
        }
    )

    login = client.post(
        "/auth/login",
        json={
            "email": "duplicatecat@example.com",
            "password": "TestPassword123!"
        }
    )

    headers = {
        "Authorization": f"Bearer {login.json()['access_token']}"
    }

    category_data = {"name": "Insurance"}

    first = client.post(
        "/categories", headers=headers, json=category_data
    )
    second = client.post(
        "/categories", headers=headers, json=category_data
    )

    assert first.status_code == 201
    assert second.status_code == 409
    assert second.json()["detail"] == "Category already exists"


def test_update_category_with_empty_data(client):
    client.post(
        "/auth/register",
        json={
            "full_name": "Empty Category User",
            "email": "emptycat@example.com",
            "password": "TestPassword123!"
        }
    )

    login = client.post(
        "/auth/login",
        json={
            "email": "emptycat@example.com",
            "password": "TestPassword123!"
        }
    )

    headers = {
        "Authorization": f"Bearer {login.json()['access_token']}"
    }

    created = client.post(
        "/categories",
        headers=headers,
        json={"name": "Insurance"}
    )

    category_id = created.json()["id"]

    response = client.patch(
        f"/categories/{category_id}",
        headers=headers,
        json={}
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "No fields provided for update"


def test_update_category_with_empty_name(client):
    client.post(
        "/auth/register",
        json={
            "full_name": "Empty Category Name User",
            "email": "emptycatname@example.com",
            "password": "TestPassword123!"
        }
    )

    login = client.post(
        "/auth/login",
        json={
            "email": "emptycatname@example.com",
            "password": "TestPassword123!"
        }
    )

    headers = {
        "Authorization": f"Bearer {login.json()['access_token']}"
    }

    created = client.post(
        "/categories",
        headers=headers,
        json={"name": "Insurance"}
    )

    category_id = created.json()["id"]

    response = client.patch(
        f"/categories/{category_id}",
        headers=headers,
        json={"name": "   "}
    )

    assert response.status_code == 422
    assert response.json()["detail"] == "Category name cannot be empty"


def test_update_category_with_duplicate_name(client):
    client.post(
        "/auth/register",
        json={
            "full_name": "Duplicate Update User",
            "email": "duplicateupdate@example.com",
            "password": "TestPassword123!"
        }
    )

    login = client.post(
        "/auth/login",
        json={
            "email": "duplicateupdate@example.com",
            "password": "TestPassword123!"
        }
    )

    headers = {
        "Authorization": f"Bearer {login.json()['access_token']}"
    }

    first = client.post(
        "/categories",
        headers=headers,
        json={"name": "Insurance"}
    )

    client.post(
        "/categories",
        headers=headers,
        json={"name": "Documents"}
    )

    category_id = first.json()["id"]

    response = client.patch(
        f"/categories/{category_id}",
        headers=headers,
        json={"name": "Documents"}
    )

    assert response.status_code == 409
    assert response.json()["detail"] == "Category already exists"


def test_missing_secret_key_raises_error(tmp_path):
    import os
    import subprocess
    import sys
    from pathlib import Path

    project_root = str(Path(__file__).resolve().parents[1])

    env = os.environ.copy()
    env.pop("SECRET_KEY", None)
    env["PYTHONPATH"] = project_root

    result = subprocess.run(
        [sys.executable, "-c", "import app.core.config"],
        cwd=tmp_path,
        env=env,
        capture_output=True,
        text=True
    )

    assert result.returncode != 0
    assert "SECRET_KEY is missing from .env" in result.stderr


def test_missing_database_url_raises_error(tmp_path):
    import os
    import subprocess
    import sys
    from pathlib import Path

    project_root = str(Path(__file__).resolve().parents[1])

    env = os.environ.copy()
    env.pop("DATABASE_URL", None)
    env["PYTHONPATH"] = project_root

    result = subprocess.run(
        [sys.executable, "-c", "import app.database.connection"],
        cwd=tmp_path,
        env=env,
        capture_output=True,
        text=True
    )

    assert result.returncode != 0
    assert "DATABASE_URL is missing from .env file" in result.stderr
