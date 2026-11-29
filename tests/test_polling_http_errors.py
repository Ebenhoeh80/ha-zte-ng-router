"""Offline regressions for conclusive HTTP 403/404 polling failures."""

import importlib.util
import sys
import types
import unittest
from pathlib import Path
from unittest.mock import AsyncMock, MagicMock, patch

ROOT = Path(__file__).resolve().parents[1] / "custom_components" / "zte_ng_router"


def load_api_module():
    """Load zte_api.py with minimal stubs; no network or Home Assistant needed."""
    aiohttp = types.ModuleType("aiohttp")
    aiohttp.ClientError = Exception
    aiohttp.ClientSession = object
    aiohttp.CookieJar = object
    core = types.ModuleType("homeassistant.core")
    core.HomeAssistant = object
    spec = importlib.util.spec_from_file_location("zte_polling_test_api", ROOT / "zte_api.py")
    module = importlib.util.module_from_spec(spec)
    with patch.dict(sys.modules, {"aiohttp": aiohttp, "homeassistant.core": core}):
        spec.loader.exec_module(module)
    return module


api_module = load_api_module()
ZteRouterApi = api_module.ZteRouterApi
ZtePollingError = api_module.ZtePollingError


class FakeHttpError(Exception):
    """Minimal stand-in for aiohttp.ClientResponseError."""

    def __init__(self, status: int) -> None:
        self.status = status
        super().__init__(f"HTTP {status}")


def response_with_error(error: Exception) -> AsyncMock:
    response = types.SimpleNamespace(raise_for_status=lambda: (_ for _ in ()).throw(error))
    context = AsyncMock()
    context.__aenter__.return_value = response
    return context


def logged_in_router(error: Exception) -> ZteRouterApi:
    api = ZteRouterApi(session=object())
    api._logged_in = True
    api._session_id = "a" * 32
    api._session = types.SimpleNamespace(post=MagicMock(return_value=response_with_error(error)))
    return api


class PollingHttpErrorTests(unittest.IsolatedAsyncioTestCase):
    async def test_full_polling_reports_403(self):
        api = logged_in_router(FakeHttpError(403))
        with self.assertRaises(ZtePollingError) as raised:
            await api.async_update_all()
        self.assertEqual(raised.exception.status, 403)
        # Forbidden invalidates the session; it does not claim a rejected password.
        self.assertFalse(api.is_logged_in)
        self.assertNotIsInstance(raised.exception, api_module.ZteAuthError)

    async def test_full_polling_reports_404(self):
        api = logged_in_router(FakeHttpError(404))
        with self.assertRaises(ZtePollingError) as raised:
            await api.async_update_all()
        self.assertEqual(raised.exception.status, 404)
        self.assertTrue(api.is_logged_in)

    async def test_other_errors_remain_per_call_failures(self):
        api = logged_in_router(RuntimeError("offline"))
        results = await api.async_call_ubus_batch(
            [{"service": "zwrt_router.api", "method": "router_get_status"}]
        )
        self.assertEqual(len(results), 1)
        self.assertFalse(results[0]["success"])
        self.assertEqual(results[0]["error"], {"message": "RuntimeError"})


if __name__ == "__main__":
    unittest.main()
