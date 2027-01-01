from dataclasses import dataclass


@dataclass(frozen=True)
class TenantContext:
    organization_id: int
    user_id: int


def get_tenant_context() -> TenantContext:

    return TenantContext(
        organization_id=1,
        user_id=2,
    )