# === Stage 9: Смена статуса ===
# Project: CakeDesigner
ALLOWED_TRANSITIONS = {
    "draft": {"design", "production"},
    "design": {"production", "cancelled"},
    "production": {"baked", "cancelled"},
    "baked": {"delivered", "cancelled"},
    "delivered": {"cancelled"},
    "cancelled": set(),
}

VALID_REASONS = {
    "baked": ["ready_for_delivery"],
    "delivered": ["delivered_to_customer", "cancelled"],
    "cancelled": ["customer_request", "technical_issue"],
}


def is_transition_allowed(current_status, next_status):
    """Return True if a cake can move from current_status to next_status."""
    return next_status in ALLOWED_TRANSITIONS.get(current_status, set())


def get_valid_reasons(next_status):
    """Return the list of reason codes accepted for the target status."""
    return list(VALID_REASONS.get(next_status, []))


class TransitionError(Exception):
    """Raised when a status change is not permitted or a reason is invalid."""
    pass


def transition_cake(cake, next_status, reason):
    """
    Update a cake's status, validating the transition and its reason.

    cake: a Cake-like object exposing 'status' and 'set_status(reason)'.
    """
    current_status = cake.status
    next_status = next_status
    if not is_transition_allowed(current_status, next_status):
        raise TransitionError(
            f"Cannot move cake from '{current_status}' to '{next_status}'"
        )

    if reason not in get_valid_reasons(next_status):
        raise TransitionError(
            f"Invalid reason '{reason}' for status '{next_status}'. "
            f"Allowed reasons: {get_valid_reasons(next_status)}"
        )

    cake.set_status(next_status, reason)
    return cake
