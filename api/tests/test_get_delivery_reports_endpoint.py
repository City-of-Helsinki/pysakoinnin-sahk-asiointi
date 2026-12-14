from datetime import datetime, timedelta

import pytest
from django.utils import timezone

from message_service.models import DeliveryReport


@pytest.fixture(autouse=True)
def setup_api_key(settings):
    settings.PASI_API_KEY = "test-key"


def auth_headers():
    return {"HTTP_AUTHORIZATION": "Bearer test-key"}


@pytest.mark.django_db
def test_get_delivery_reports_returns_all(client):
    DeliveryReport.objects.create(transaction_id="tx1")
    DeliveryReport.objects.create(transaction_id="tx2")

    response = client.get("/api/v1/getDeliveryReports", **auth_headers())

    assert response.status_code == 200
    assert len(response.json()["items"]) == 2


@pytest.mark.django_db
def test_get_delivery_reports_filter_by_transaction_id(client):
    DeliveryReport.objects.create(transaction_id="tx1")
    DeliveryReport.objects.create(transaction_id="tx2")

    response = client.get(
        "/api/v1/getDeliveryReports?transaction_id=tx1", **auth_headers()
    )

    assert response.status_code == 200
    items = response.json()["items"]
    assert len(items) == 1
    assert items[0]["transaction_id"] == "tx1"


@pytest.mark.django_db
@pytest.mark.parametrize(
    "changed_after_text",
    [
        "2025-01-01T12:00:00+02:00",
        "2025-01-01",
        "2025-01-01T12:00:00",
    ],
    ids=["with-timezone", "date-only", "without-timezone"],
)
def test_get_delivery_reports_filter_by_changed_after(client, changed_after_text):
    changed_after = datetime.fromisoformat(changed_after_text)
    if timezone.is_naive(changed_after):
        changed_after = timezone.make_aware(
            changed_after, timezone.get_default_timezone()
        )
    before = DeliveryReport.objects.create(transaction_id="before")
    exactly_at = DeliveryReport.objects.create(transaction_id="exactly_at")
    after = DeliveryReport.objects.create(transaction_id="after")
    DeliveryReport.objects.filter(pk=before.pk).update(
        updated_at=changed_after - timedelta(seconds=1)
    )
    DeliveryReport.objects.filter(pk=exactly_at.pk).update(updated_at=changed_after)
    DeliveryReport.objects.filter(pk=after.pk).update(
        updated_at=changed_after + timedelta(seconds=1)
    )

    response = client.get(
        "/api/v1/getDeliveryReports",
        {"changed_after": changed_after_text},
        **auth_headers(),
    )

    assert response.status_code == 200
    items = response.json()["items"]
    assert len(items) == 1
    assert items[0]["transaction_id"] == "after"


@pytest.mark.django_db
def test_get_delivery_reports_filter_no_match(client):
    DeliveryReport.objects.create(transaction_id="tx1")

    response = client.get(
        "/api/v1/getDeliveryReports?transaction_id=nope", **auth_headers()
    )

    assert response.status_code == 200
    assert response.json()["items"] == []


@pytest.mark.django_db
def test_get_delivery_reports_response_shape(client):
    DeliveryReport.objects.create(transaction_id="tx1")

    response = client.get(
        "/api/v1/getDeliveryReports?transaction_id=tx1", **auth_headers()
    )

    assert response.status_code == 200
    item = response.json()["items"][0]
    assert set(item.keys()) == {
        "id",
        "transaction_id",
        "suomifi_id",
        "created_at",
        "updated_at",
        "sent_at",
        "read_at",
        "status",
        "message_type",
    }


@pytest.mark.django_db
def test_get_delivery_reports_limit_above_max_is_rejected(client):
    ok = client.get("/api/v1/getDeliveryReports?limit=1000", **auth_headers())
    too_many = client.get("/api/v1/getDeliveryReports?limit=1001", **auth_headers())

    assert ok.status_code == 200
    assert too_many.status_code == 422


@pytest.mark.django_db
def test_get_delivery_reports_unauthorized(client):
    response = client.get("/api/v1/getDeliveryReports")

    assert response.status_code == 401
