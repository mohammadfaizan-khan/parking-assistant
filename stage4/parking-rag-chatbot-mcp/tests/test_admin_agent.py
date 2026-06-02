from app.admin.admin_agent import (
    approve_reservation,
    reject_reservation
)


# def test_approve_reservation():

#     result = approve_reservation(1)

#     assert result is True


def test_reject_reservation():

    result = reject_reservation(1)

    assert result is True