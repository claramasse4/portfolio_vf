from types import SimpleNamespace

import pytest
from fastapi import HTTPException
from fastapi.security import HTTPAuthorizationCredentials

from portfolio_api.api import admin_auth


@pytest.mark.asyncio
async def test_admin_key_is_required_and_compared(monkeypatch):
    monkeypatch.setattr(
        admin_auth, "get_settings", lambda: SimpleNamespace(admin_api_key="test-secret")
    )

    await admin_auth.require_admin(
        HTTPAuthorizationCredentials(scheme="Bearer", credentials="test-secret")
    )

    with pytest.raises(HTTPException) as error:
        await admin_auth.require_admin(
            HTTPAuthorizationCredentials(scheme="Bearer", credentials="wrong")
        )
    assert error.value.status_code == 403


@pytest.mark.asyncio
async def test_admin_operations_are_disabled_without_a_configured_key(monkeypatch):
    monkeypatch.setattr(
        admin_auth, "get_settings", lambda: SimpleNamespace(admin_api_key=None)
    )

    with pytest.raises(HTTPException) as error:
        await admin_auth.require_admin(None)
    assert error.value.status_code == 503
