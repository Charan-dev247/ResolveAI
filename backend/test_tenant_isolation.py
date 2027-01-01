
from fastapi.testclient import TestClient

from app.main import app
from app.core.tenant import TenantContext, get_tenant_context


BASE_URL = "/api/v1/tickets"

context_a = TenantContext(
    organization_id=1,
    user_id=2,
)

context_b = TenantContext(
    organization_id=2,
    user_id=3,
)


def switch_tenant(context: TenantContext):

    app.dependency_overrides[get_tenant_context] = (
        lambda: context
    )


def check(response, expected_status, test_name):

    assert response.status_code == expected_status, (
        f"{test_name} failed: "
        f"Expected {expected_status}, "
        f"received {response.status_code}. "
        f"Response: {response.text}"
    )

    print(f"PASS: {test_name}")


def run_tests():

    created_tickets = []

    try:
        with TestClient(app) as client:

            try:

                # Test 1: Create Organization A ticket

                switch_tenant(context_a)

                response = client.post(
                    BASE_URL,
                    json={
                        "title": "Organization A test ticket",
                        "description": "Temporary ticket for tenant isolation testing.",
                        "priority": "high",
                    },
                )

                check(response, 201, "Organization A creates ticket")

                ticket_a = response.json()["id"]
                created_tickets.append((context_a, ticket_a))

                assert response.json()["organization_id"] == 1
                assert response.json()["created_by_id"] == 2


                # Test 2: Create Organization B ticket

                switch_tenant(context_b)

                response = client.post(
                    BASE_URL,
                    json={
                        "title": "Organization B test ticket",
                        "description": "Temporary ticket for tenant isolation testing.",
                        "priority": "medium",
                    },
                )

                check(response, 201, "Organization B creates ticket")

                ticket_b = response.json()["id"]
                created_tickets.append((context_b, ticket_b))

                assert response.json()["organization_id"] == 2
                assert response.json()["created_by_id"] == 3


                # Test both directions of tenant isolation

                for context, own_id, other_id, other_user in [
                    (context_a, ticket_a, ticket_b, 3),
                    (context_b, ticket_b, ticket_a, 2),
                ]:

                    switch_tenant(context)

                    org = context.organization_id

                    print(f"\nTesting Organization {org}")


                    # Test 3: List isolation

                    response = client.get(BASE_URL)

                    check(response, 200, "List tickets")

                    tickets = response.json()

                    assert all(
                        ticket["organization_id"] == org
                        for ticket in tickets
                    )

                    assert own_id in [
                        ticket["id"] for ticket in tickets
                    ]

                    assert other_id not in [
                        ticket["id"] for ticket in tickets
                    ]

                    print("PASS: List isolation")


                    # Test 4: Access own ticket

                    response = client.get(
                        f"{BASE_URL}/{own_id}"
                    )

                    check(response, 200, "Access own ticket")


                    # Test 5: Access another tenant's ticket

                    response = client.get(
                        f"{BASE_URL}/{other_id}"
                    )

                    check(response, 404, "Cross-tenant retrieval blocked")


                    # Test 6: Replace another tenant's ticket

                    response = client.put(
                        f"{BASE_URL}/{other_id}",
                        json={
                            "title": "Unauthorized update",
                            "description": "Testing cross-tenant replacement.",
                            "priority": "low",
                            "status": "resolved",
                        },
                    )

                    check(response, 404, "Cross-tenant replacement blocked")


                    # Test 7: Update another tenant's ticket status

                    response = client.patch(
                        f"{BASE_URL}/{other_id}",
                        json={
                            "status": "resolved",
                        },
                    )

                    check(response, 404, "Cross-tenant status update blocked")


                    # Test 8: Assign another tenant's ticket

                    response = client.patch(
                        f"{BASE_URL}/{other_id}/assign",
                        json={
                            "assigned_to_id": context.user_id,
                        },
                    )

                    check(response, 404, "Cross-tenant ticket assignment blocked")


                    # Test 9: Assign own ticket to another tenant's user

                    response = client.patch(
                        f"{BASE_URL}/{own_id}/assign",
                        json={
                            "assigned_to_id": other_user,
                        },
                    )

                    check(response, 400, "Cross-tenant agent assignment blocked")


                    # Test 10: Delete another tenant's ticket

                    response = client.delete(
                        f"{BASE_URL}/{other_id}"
                    )

                    check(response, 404, "Cross-tenant deletion blocked")


                # Verify both tickets remain unchanged

                for context, ticket_id, expected_title in [
                    (context_a, ticket_a, "Organization A test ticket"),
                    (context_b, ticket_b, "Organization B test ticket"),
                ]:

                    switch_tenant(context)

                    response = client.get(
                        f"{BASE_URL}/{ticket_id}"
                    )

                    check(response, 200, "Verify ticket still exists")

                    ticket = response.json()

                    assert ticket["title"] == expected_title
                    assert ticket["status"] == "open"
                    assert ticket["assigned_to_id"] is None

                    print("PASS: Ticket data integrity preserved")


                print("\nALL TENANT ISOLATION TESTS PASSED")


            finally:

                # Remove only the temporary test tickets

                print("\nCleaning up test data...")

                for context, ticket_id in created_tickets:

                    switch_tenant(context)

                    response = client.delete(
                        f"{BASE_URL}/{ticket_id}"
                    )

                    check(response, 204, f"Cleaned up ticket {ticket_id}")


    finally:

        # Restore the application's original dependency

        app.dependency_overrides.pop(
            get_tenant_context,
            None,
        )


if __name__ == "__main__":

    run_tests()
