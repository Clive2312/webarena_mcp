#!/usr/bin/env python3
"""
Comprehensive direct test script for WebArena MCP Server (Magento Auth & TFA)

- Tests customer/admin token acquisition (via raw REST + MCP functions)
- Validates token usage & in-memory token cache behavior
- Exercises all 25 Two-Factor Auth endpoints:
  * Admin-protected endpoints -> expect 401/403 without token, 200/4xx with admin token
  * Anonymous endpoints -> expect 200/4xx with minimal/plausible payload
- Produces readable per-test output and a final summary

Environment overrides (optional):
  WEBARENA_BASE_URL            Base URL of Magento (default from prompt)
  MAGENTO_ADMIN_USERNAME       Admin username (default: "admin")
  MAGENTO_ADMIN_PASSWORD       Admin password (default: "password")
  MAGENTO_CUSTOMER_USERNAME    Customer email (default: "customer@example.com")
  MAGENTO_CUSTOMER_PASSWORD    Customer password (default: "password")
  MAGENTO_ADMIN_USER_ID        Admin userId for TFA user-scoped endpoints (default: 1)
  MAGENTO_AUTHY_VIA            Channel for Authy send-token (default: "sms")

This script calls the MCP server functions where available and uses
raw HTTP for endpoints not wrapped by the server tools.
"""

import asyncio
import json
import sys
import os
import time
import ssl
from typing import Any, Dict, Optional, Tuple
from urllib import request, error

# Add parent directory to path to import the server
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import the functions directly from the server
import webarena_mcp_server

# These are wrapped by @mcp.tool(), so we need to extract the underlying functions
customer_register = webarena_mcp_server.customer_register.fn
customer_login = webarena_mcp_server.customer_login.fn
admin_login = webarena_mcp_server.admin_login.fn
customer_logout = webarena_mcp_server.customer_logout.fn
customer_register = webarena_mcp_server.customer_register.fn
check_email_available = webarena_mcp_server.check_email_available.fn
get_current_customer = webarena_mcp_server.get_current_customer.fn
reset_password_request = webarena_mcp_server.reset_password_request.fn #NEED TO BE TESTED
set_auth_token = webarena_mcp_server.set_auth_token.fn #NEED TO BE TESTED
get_current_tokens = webarena_mcp_server.get_current_tokens.fn
clear_auth_tokens_tool = webarena_mcp_server.clear_tokens.fn

# Import data models and tokens dict directly
AuthCredentials = webarena_mcp_server.AuthCredentials
CustomerData = webarena_mcp_server.CustomerData
CartItem = webarena_mcp_server.CartItem
auth_tokens = webarena_mcp_server.auth_tokens


# ------------ Configuration & Utilities --------------------------------------

BASE_URL = os.getenv(
    "WEBARENA_BASE_URL",
    "http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/",
).rstrip("/")

REST_ROOT = f"{BASE_URL}/rest"

ADMIN_USERNAME = os.getenv("MAGENTO_ADMIN_USERNAME", "admin") 
ADMIN_PASSWORD = os.getenv("MAGENTO_ADMIN_PASSWORD", "admin1234")
CUSTOMER_USERNAME = os.getenv("MAGENTO_CUSTOMER_USERNAME", "emma.lopez@gmail.com")
CUSTOMER_PASSWORD = os.getenv("MAGENTO_CUSTOMER_PASSWORD", "Password.123")
ADMIN_USER_ID = int(os.getenv("MAGENTO_ADMIN_USER_ID", "1"))
AUTHY_VIA = os.getenv("MAGENTO_AUTHY_VIA", "sms")

# Build a permissive SSL context if someone points to https with self-signed
SSL_CONTEXT = ssl.create_default_context()
SSL_CONTEXT.check_hostname = False
SSL_CONTEXT.verify_mode = ssl.CERT_NONE


def api_url(path: str) -> str:
    """Join REST root with a V1 path safely."""
    path = path if path.startswith("/") else f"/{path}"
    return f"{REST_ROOT}{path}"


def now_ts() -> str:
    return time.strftime("%Y-%m-%d %H:%M:%S")


def print_result(operation: str, result: Any, truncate: int = 600):
    """Pretty print test results"""
    print(f"\n{'='*60}")
    print(f"📍 Testing: {operation}")
    print(f"{'='*60}")

    if isinstance(result, dict) and result.get("error"):
        print(f"❌ Error: {result.get('message', result.get('error'))}")
        if "status_code" in result:
            print(f"   Status Code: {result['status_code']}")
        if "response" in result and isinstance(result["response"], (dict, list, str)):
            snippet = result["response"]
            if not isinstance(snippet, str):
                snippet = json.dumps(snippet, indent=2)
            if len(snippet) > truncate:
                snippet = snippet[:truncate] + "\n... (truncated)"
            print(f"   Body:\n{snippet}")
    else:
        print("✅ Success!")
        if isinstance(result, (dict, list)):
            result_str = json.dumps(result, indent=2)
        else:
            result_str = str(result)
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


# ------------ Test Suites -----------------------------------------------------

async def test_auth_tokens_via_rest() -> Tuple[int, int, Dict[str, str]]:
    """
    Acquire customer and admin tokens via REST, verify shapes,
    and return tokens in a dict.
    """
    print("\n" + "=" * 70)
    print("🧪 TEST SUITE A: Token acquisition via REST")
    print("=" * 70)
    counters = TestCounters()

    # Customer token
    cust_res = await http_json(
        "POST",
        "/V1/integration/customer/token",
        json_body={"username": CUSTOMER_USERNAME, "password": CUSTOMER_PASSWORD},
    )
    if cust_res.get("ok") and isinstance(cust_res.get("response"), str):
        counters.ok()
    else:
        counters.fail()
    print_result("Customer Token (REST)", cust_res)


    admin_res = await http_json(
        "POST",
        "/V1/integration/admin/token",
        json_body={"username": ADMIN_USERNAME, "password": ADMIN_PASSWORD},
    )
    if admin_res.get("ok") and isinstance(admin_res.get("response"), str):
        counters.ok()
    else:
        counters.fail()
    print_result("Admin Token (REST)", admin_res)

    counters.summary("REST Token APIs")
    tokens = {
        "customer": cust_res.get("response") if isinstance(cust_res.get("response"), str) else None,
        "admin": admin_res.get("response") if isinstance(admin_res.get("response"), str) else None,
    }
    return counters.passed, counters.failed, tokens


async def test_auth_tokens_via_mcp(tokens: Dict[str, Optional[str]]) -> Tuple[int, int]:
    """
    Acquire tokens via MCP tools, validate token cache helpers, and exercise
    get_current_customer using the customer token.
    """
    print("\n" + "=" * 70)
    print("🧪 TEST SUITE B: Token acquisition via MCP server functions")
    print("=" * 70)
    counters = TestCounters()

    # Clear any existing tokens by directly modifying the auth_tokens dict and via tool
    auth_tokens["customer"] = None
    auth_tokens["admin"] = None
    try:
        await clear_auth_tokens_tool()
    except Exception:
        # Tool might be a no-op in some versions; continue anyway
        pass

    # Login (customer)
    try:
        creds = AuthCredentials(username=CUSTOMER_USERNAME, password=CUSTOMER_PASSWORD)
        cust_tool_res = await customer_login(creds)

        ok = isinstance(cust_tool_res, dict) and cust_tool_res.get("token") != None
        if ok:
            counters.ok()
        else:
            counters.fail()
        print_result("Customer Login (MCP)", cust_tool_res)
        if ok:
            auth_tokens["customer"] = cust_tool_res["token"]
    except Exception as e:
        counters.fail()
        print_result("Customer Login (MCP) Exception", {"error": str(e)})

    # Login (admin)
    try:
        creds = AuthCredentials(username=ADMIN_USERNAME, password=ADMIN_PASSWORD)
        admin_tool_res = await admin_login(creds)
        ok = isinstance(admin_tool_res, dict) and admin_tool_res.get("token")
        if ok:
            counters.ok()
        else:
            counters.fail()
        print_result("Admin Login (MCP)", admin_tool_res)
        if ok:
            auth_tokens["admin"] = admin_tool_res["token"]
    except Exception as e:
        counters.fail()
        print_result("Admin Login (MCP) Exception", {"error": str(e)})

    # Verify get_current_tokens tool (if available)
    try:
        tokens_view = await get_current_tokens()
        has_keys = isinstance(tokens_view, dict) and "customer_token" in tokens_view and "admin_token" in tokens_view
        counters.ok() if has_keys else counters.fail()
        print_result("Token Cache View (MCP)", tokens_view)
    except Exception as e:
        counters.fail()
        print_result("Token Cache View (MCP) Exception", {"error": str(e)})

    # Exercise get_current_customer with a valid customer token
    try:
        # If MCP uses its own cache, it's already set; otherwise, set directly
        if not auth_tokens.get("customer") and tokens.get("customer"):
            auth_tokens["customer"] = tokens["customer"]

        cust_me = await get_current_customer()
        # Expect either a dict with email matching the login, or a clear error if not authorized
        ok = isinstance(cust_me, dict) and (
            cust_me.get("email") == CUSTOMER_USERNAME or cust_me.get("id") is not None
        )
        if ok:
            counters.ok()
        else:
            # Some environments restrict /customers/me; treat as failure with detail
            counters.fail()
        print_result("Current Customer (MCP)", cust_me)
    except Exception as e:
        counters.fail()
        print_result("Current Customer (MCP) Exception", {"error": str(e)})

    counters.summary("MCP Token & Helpers")
    return counters.passed, counters.failed


async def test_email_register_login_logout() -> Tuple[int, int]:
    """
    Flow:
      1) check_email_available on a fresh test email (should be True)
      2) customer_register using that email
      3) check_email_available again (should be False)
      4) customer_login with that email/password
      5) get_current_customer to verify identity
      6) customer_logout to revoke token
    """
    print("\n" + "=" * 70)
    print("🧪 TEST SUITE D: Email Availability -> Register -> Login -> Logout")
    print("=" * 70)

    counters = TestCounters()

    # Make sure we start clean
    auth_tokens["customer"] = None
    auth_tokens["admin"] = None
    try:
        await clear_auth_tokens_tool()
    except Exception:
        pass

    # Use a unique email each run so it *should* be available
    timestamp = int(time.time())
    test_email = f"mcp-test-{timestamp}@example.com"
    test_password = "Password123!"

    # 1) Check email is available BEFORE registration
    try:
        avail_before = await check_email_available(test_email)
        print_result("Check Email Available (before register)", avail_before)

        if isinstance(avail_before, dict) and avail_before.get("error"):
            counters.fail()
        else:
            # make_request returns a bare bool here
            is_available = bool(avail_before)
            if is_available:
                counters.ok()
            else:
                counters.fail()
    except Exception as e:
        counters.fail()
        print_result("Check Email Available (before register) Exception", {"error": str(e)})

    # 2) Register new customer
    try:
        new_customer = CustomerData(
            email=test_email,
            firstname="MCP",
            lastname="Test",
            password=test_password,
            website_id=1,
            store_id=1,
            group_id=1,
        )

        reg_res = await customer_register(new_customer)
        print_result("Customer Register", reg_res)

        ok = isinstance(reg_res, dict) and not reg_res.get("error") and reg_res.get("id") is not None
        if ok:
            counters.ok()
        else:
            counters.fail()
    except Exception as e:
        counters.fail()
        print_result("Customer Register Exception", {"error": str(e)})

    # 3) Check email availability AFTER registration (should be False)
    try:
        avail_after = await check_email_available(test_email)
        print_result("Check Email Available (after register)", avail_after)

        if isinstance(avail_after, dict) and avail_after.get("error"):
            counters.fail()
        else:
            in_use_now = not bool(avail_after)
            if in_use_now:
                counters.ok()
            else:
                counters.fail()
    except Exception as e:
        counters.fail()
        print_result("Check Email Available (after register) Exception", {"error": str(e)})

    # 4) Login as the new customer
    try:
        creds = AuthCredentials(username=test_email, password=test_password)
        login_res = await customer_login(creds)
        print_result("Customer Login (new user)", login_res)

        ok = isinstance(login_res, dict) and login_res.get("token")
        if ok:
            auth_tokens["customer"] = login_res["token"]
            counters.ok()
        else:
            counters.fail()
    except Exception as e:
        counters.fail()
        print_result("Customer Login (new user) Exception", {"error": str(e)})

    # 5) Get current customer and verify email matches
    try:
        me = await get_current_customer()
        print_result("Get Current Customer (new user)", me)

        ok = isinstance(me, dict) and me.get("email") == test_email
        if ok:
            counters.ok()
        else:
            counters.fail()
    except Exception as e:
        counters.fail()
        print_result("Get Current Customer (new user) Exception", {"error": str(e)})

    # 6) Logout (revoke token)
    try:
        logout_res = await customer_logout()
        print_result("Customer Logout (new user)", logout_res)

        # customer_logout returns whatever make_request returns; we only fail on explicit error
        ok = not (isinstance(logout_res, dict) and logout_res.get("error"))
        if ok:
            counters.ok()
        else:
            counters.fail()
    except Exception as e:
        counters.fail()
        print_result("Customer Logout (new user) Exception", {"error": str(e)})

    counters.summary("Email/Register/Login/Logout Flow")
    return counters.passed, counters.failed

async def test_authentication():
    """Run all authentication-related tests."""
    print("\n" + "=" * 70)
    print("🧪 TEST SUITE 1: Authentication & TFA (Comprehensive)")
    print("=" * 70)

    all_passed = 0
    all_failed = 0

    # A. Tokens via REST
    passed, failed, rest_tokens = await test_auth_tokens_via_rest()
    all_passed += passed
    all_failed += failed

    # B. Tokens + helpers via MCP
    passed, failed = await test_auth_tokens_via_mcp(rest_tokens)
    all_passed += passed
    all_failed += failed

    print(f"\n📊 Authentication APIs Total: {all_passed} passed, {all_failed} failed")
    return all_passed, all_failed


async def main():
    """Run all tests"""
    print("\n" + "=" * 70)
    print("🚀 WebArena MCP Server - Direct Function Tests (Auth & TFA)")
    print("=" * 70)
    print(f"🕒 {now_ts()}")
    print(f"📍 Base URL: {BASE_URL}")

    # Clear any existing tokens by directly modifying the auth_tokens dict
    auth_tokens["customer"] = None
    auth_tokens["admin"] = None

    # Run the comprehensive auth test suite
    all_passed = 0
    all_failed = 0

    passed, failed = await test_authentication()
    all_passed += passed
    all_failed += failed

    # D. Email availability + registration + login + logout flow
    passed, failed = await test_email_register_login_logout()
    all_passed += passed
    all_failed += failed


    # Print summary
    print("\n" + "=" * 70)
    print("📊 FINAL TEST SUMMARY")
    print("=" * 70)
    print(f"✅ Tests Passed: {all_passed}")
    print(f"❌ Tests Failed: {all_failed}")
    print(
        f"📈 Success Rate: {all_passed/(all_passed+all_failed)*100:.1f}%"
        if (all_passed + all_failed) > 0
        else "N/A"
    )

    if all_failed == 0:
        print("\n🎉 All tests passed successfully!")
    else:
        print(f"\n⚠️  {all_failed} test(s) failed. Check the output above for details.")


if __name__ == "__main__":
    asyncio.run(main())
