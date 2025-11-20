#!/usr/bin/env python3
"""
Simple direct test script for WebArena MCP Server
Tests the server functions without using the MCP protocol
"""

import asyncio
import json
import sys
import os

from typing import Any, Dict, Optional, Tuple
from urllib import request, error

# Add parent directory to path to import the server
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import the functions directly from the server
import webarena_mcp_server

# These are wrapped by @mcp.tool(), so we need to extract the underlying functions
get_countries = webarena_mcp_server.get_countries.fn
get_currency = webarena_mcp_server.get_currency.fn
create_guest_cart = webarena_mcp_server.create_guest_cart.fn
get_guest_cart = webarena_mcp_server.get_guest_cart.fn
add_to_guest_cart = webarena_mcp_server.add_to_guest_cart.fn

set_shipping_address = webarena_mcp_server.set_shipping_address.fn
set_billing_address = webarena_mcp_server.set_billing_address.fn
get_shipping_methods = webarena_mcp_server.get_shipping_methods.fn
get_payment_methods = webarena_mcp_server.get_payment_methods.fn
place_order = webarena_mcp_server.place_order.fn

# Import data models and tokens dict directly
AuthCredentials = webarena_mcp_server.AuthCredentials
CustomerData = webarena_mcp_server.CustomerData
CartItem = webarena_mcp_server.CartItem
auth_tokens = webarena_mcp_server.auth_tokens


def print_result(operation: str, result: any, truncate: int = 500):
    """Pretty print test results"""
    print(f"\n{'='*60}")
    print(f"📍 Testing: {operation}")
    print(f"{'='*60}")

    if isinstance(result, dict) and result.get("error"):
        print(f"❌ Error: {result.get('message', result.get('error'))}")
        if "status_code" in result:
            print(f"   Status Code: {result['status_code']}")
    else:
        print("✅ Success!")
        result_str = json.dumps(result, indent=2) if isinstance(result, dict) else str(result)
        if len(result_str) > truncate:
            print(result_str[:truncate] + "\n... (truncated)")
        else:
            print(result_str)

class TestCounters:
    def __init__(self):
        self.passed = 0
        self.failed = 0

    def ok(self):
        self.passed += 1

    def fail(self):
        self.failed += 1

    def summary(self, title: str):
        print(f"\n📊 {title}: {self.passed} passed, {self.failed} failed")


async def http_json(
    method: str,
    path: str,
    headers: Optional[Dict[str, str]] = None,
    json_body: Optional[Dict[str, Any]] = None,
    timeout: int = 20,
) -> Dict[str, Any]:
    """
    Async wrapper around urllib to send JSON REST requests and capture responses.
    Returns dict with:
      - status_code (int)
      - ok (bool)
      - response (parsed JSON or raw text)
      - headers (dict)
      - error (str, when not ok)
    """
    url = api_url(path)
    data_bytes = None
    req_headers = {"Accept": "application/json"}
    if json_body is not None:
        data_bytes = json.dumps(json_body).encode("utf-8")
        req_headers["Content-Type"] = "application/json"
    if headers:
        req_headers.update(headers)

    def do_request() -> Dict[str, Any]:
        req = request.Request(url=url, data=data_bytes, headers=req_headers, method=method.upper())
        try:
            with request.urlopen(req, timeout=timeout, context=SSL_CONTEXT) as resp:
                status = resp.getcode()
                raw = resp.read()
                text = raw.decode("utf-8", errors="replace") if raw else ""
                parsed = None
                if text:
                    try:
                        parsed = json.loads(text)
                    except json.JSONDecodeError:
                        parsed = text
                return {
                    "status_code": status,
                    "ok": 200 <= status < 300,
                    "response": parsed,
                    "headers": dict(resp.getheaders()),
                }
        except error.HTTPError as e:
            status = e.code
            raw = e.read()
            text = raw.decode("utf-8", errors="replace") if raw else ""
            parsed = None
            if text:
                try:
                    parsed = json.loads(text)
                except json.JSONDecodeError:
                    parsed = text
            message = None
            if isinstance(parsed, dict):
                message = parsed.get("message") or parsed.get("error") or text
            else:
                message = text or f"HTTP {status}"
            return {
                "status_code": status,
                "ok": False,
                "response": parsed if parsed is not None else text,
                "headers": dict(e.headers) if e.headers else {},
                "error": message,
                "message": message,
            }
        except Exception as ex:
            return {
                "status_code": 0,
                "ok": False,
                "response": None,
                "headers": {},
                "error": f"{type(ex).__name__}: {ex}",
                "message": f"{type(ex).__name__}: {ex}",
            }

    return await asyncio.to_thread(do_request)


def expect_status(
    res: Dict[str, Any], allowed_statuses: Tuple[int, ...], operation: str, counters: TestCounters
):
    """Mark pass/fail based on allowed statuses and print a compact result."""
    status = res.get("status_code", -1)
    ok = status in allowed_statuses
    if ok:
        counters.ok()
        short = res.get("response")
        if isinstance(short, (dict, list)):
            short = json.dumps(short)[:500]
        print_result(f"{operation} (status {status} ∈ {allowed_statuses})", short if short else res)
    else:
        counters.fail()
        print_result(f"{operation} (expected {allowed_statuses}, got {status})", res)


async def test_country() -> Tuple[int, int]:
    """Test directory countries public endpoint and return (passed, failed)"""
    passed = 0
    failed = 0
    try:
        res = await get_countries()
        print_result("Get Countries (public)", res)

        ok = isinstance(res, list) and len(res) > 0 and isinstance(res[0], dict)
        if ok:
            passed += 1
        else:
            failed += 1
    except Exception as e:
        print_result("Get Countries (public) Exception", {"error": str(e)})
        failed += 1

    return passed, failed


async def test_currency() -> Tuple[int, int]:
    """Test directory currency public endpoint and return (passed, failed)"""
    passed = 0
    failed = 0
    try:
        res = await get_currency()
        print_result("Get Currency (public)", res)

        ok = (
            isinstance(res, dict)
            and "base_currency_code" in res
            and "default_display_currency_code" in res
        )
        if ok:
            passed += 1
        else:
            failed += 1
    except Exception as e:
        print_result("Get Currency (public) Exception", {"error": str(e)})
        failed += 1

    return passed, failed


# -------------------- PUBLIC (no-auth) CATALOG/STOREFRONT TESTS --------------------
async def test_public_apis():
    """
    Test only APIs that truly do NOT need an auth token
    (Required Resources = anonymous):

      - GET /V1/directory/countries
      - GET /V1/directory/currency
      - POST /V1/guest-carts
      - GET /V1/guest-carts/:cartId
      - POST /V1/guest-carts/:cartId/items
    """
    print("\n" + "=" * 70)
    print("🧪 TEST SUITE: Public (No-Auth) APIs")
    print("=" * 70)

    tests_passed = 0
    tests_failed = 0
    # Delegate countries/currency into separate focused tests
    c_passed, c_failed = await test_country()
    tests_passed += c_passed
    tests_failed += c_failed

    cur_passed, cur_failed = await test_currency()
    tests_passed += cur_passed
    tests_failed += cur_failed

    # ---- 3) Guest cart: create + fetch (public) ----
    try:
        cart_res = await create_guest_cart()
        print_result("Create Guest Cart (public)", cart_res)

        cart_id = None
        # /V1/guest-carts returns a plain string cart ID, so make_request()
        # gives us a bare str here
        if isinstance(cart_res, str):
            cart_id = cart_res
        elif isinstance(cart_res, dict) and not cart_res.get("error"):
            # being defensive in case the response shape changes
            cart_id = cart_res.get("id") or cart_res.get("cartId") or cart_res.get("quote_id")

        if cart_id:
            tests_passed += 1
        else:
            tests_failed += 1

        if cart_id:
            cart_details = await get_guest_cart(cart_id)
            print_result("Get Guest Cart (public)", cart_details)

            ok = isinstance(cart_details, dict) and not cart_details.get("error")
            if ok:
                tests_passed += 1
            else:
                tests_failed += 1

    except Exception as e:
        print_result("Guest Cart (public) Exception", {"error": str(e)})
        tests_failed += 1

    # ---- 4) Guest cart: try adding an item (public) ----
    # We mainly care that it is NOT an auth error (401/403).
    try:
        cart_res = await create_guest_cart()
        cart_id = cart_res if isinstance(cart_res, str) else None

        if cart_id:
            # Use the sample SKU from the docs; if it doesn't exist,
            # Magento will give a 400/404 but that is still "not an auth failure".
            add_res = await add_to_guest_cart(cart_id, "B0912T6WWG", 1)
            print_result("Add To Guest Cart (public)", add_res)

            if isinstance(add_res, dict) and add_res.get("error"):
                status = add_res.get("status_code")
                # treat non-auth 4xx (bad data, missing sku) as "OK"
                ok = status not in (401, 403)
            else:
                ok = True  # 2xx success

            if ok:
                tests_passed += 1
            else:
                tests_failed += 1
        else:
            tests_failed += 1
            print("❌ Could not create guest cart for add_to_guest_cart test")
    except Exception as e:
        print_result("Add To Guest Cart (public) Exception", {"error": str(e)})
        tests_failed += 1


    print(f"\n📊 Public APIs (no bearer token): {tests_passed} passed, {tests_failed} failed")
    return tests_passed, tests_failed



async def main():
    """Run all tests"""
    print("\n" + "="*70)
    print("🚀 WebArena MCP Server - Direct Function Tests")
    print("="*70)
    print(f"📍 Base URL: {os.getenv('WEBARENA_BASE_URL', 'http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/')}")

    # Clear any existing tokens by directly modifying the auth_tokens dict
    auth_tokens["customer"] = None
    auth_tokens["admin"] = None

    # Run test suites
    all_passed = 0
    all_failed = 0

   # Only run the public, no-auth suite
    passed, failed = await test_public_apis()
    all_passed += passed
    all_failed += failed


    # Print summary
    print("\n" + "="*70)
    print("📊 FINAL TEST SUMMARY")
    print("="*70)
    print(f"✅ Tests Passed: {all_passed}")
    print(f"❌ Tests Failed: {all_failed}")
    print(f"📈 Success Rate: {all_passed/(all_passed+all_failed)*100:.1f}%" if (all_passed+all_failed) > 0 else "N/A")

    if all_failed == 0:
        print("\n🎉 All tests passed successfully!")
    else:
        print(f"\n⚠️  {all_failed} test(s) failed. Check the output above for details.")


if __name__ == "__main__":
    # Check if server is running
    base_url = os.getenv("WEBARENA_BASE_URL", "http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/")
    print(f"\n⚠️  Make sure WebArena is running at: {base_url}")
    print("If not, the tests will fail with connection errors.\n")

    response = input("Continue with tests? (y/n): ")
    if response.lower() == 'y':
        asyncio.run(main())
    else:
        print("Tests cancelled.")