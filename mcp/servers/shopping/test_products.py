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
admin_login = webarena_mcp_server.admin_login.fn 
customer_login = webarena_mcp_server.customer_login.fn

get_products = webarena_mcp_server.get_products.fn
get_product_by_sku = webarena_mcp_server.get_product_by_sku.fn
search_products = webarena_mcp_server.search_products.fn
get_product_types = webarena_mcp_server.get_product_types.fn
get_product_attributes = webarena_mcp_server.get_product_attributes.fn
update_product = webarena_mcp_server.update_product.fn
delete_product = webarena_mcp_server.delete_product.fn
create_product = webarena_mcp_server.create_product.fn

# Import data models and tokens dict directly
AuthCredentials = webarena_mcp_server.AuthCredentials
CustomerData = webarena_mcp_server.CustomerData
CartItem = webarena_mcp_server.CartItem
ProductData = webarena_mcp_server.ProductData
auth_tokens = webarena_mcp_server.auth_tokens

# Credentials for catalog tests using customer token
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin1234"
CUSTOMER_USERNAME = "emma.lopez@gmail.com"
CUSTOMER_PASSWORD = "Password.123"

# Known catalog fixtures (from sample data)
KNOWN_PRODUCT_SKU = "B075V9G9PM"   # backpack from Magento sample data
KNOWN_CATEGORY_ID = 2           # "Default Category" in a vanilla Magento install

# new product
PRODUCTDATA = ProductData(
    sku="12345-TEST-SKU-TO-DELETE",
    name="Test Product to Delete",
    price=49.99,
    status=1,
    type_id="simple",
    attribute_set_id=4,
)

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


async def run_mcp_call_for_products(
    name: str,
    coro,
    is_admin_only: bool,
    tests_passed: int,
    tests_failed: int,
) -> Tuple[int, int]:
    """
    Run an MCP tool coroutine that ultimately calls a Magento REST endpoint.

    If is_admin_only:
      - Treat 401/403 error as PASS (customer should not be allowed).
      - Treat 2xx/normal JSON response as PASS (env might have relaxed ACLs).
      - Anything else is FAIL.

    If not is_admin_only:
      - Expect a normal JSON response. Errors are FAIL.
    """
    try:
        result = await coro
        print_result(name, result)

        if isinstance(result, dict) and result.get("error"):
            # pull whatever field your make_request puts the status in:
            status = (
                result.get("status_code")
                or result.get("status")
                or result.get("http_status")
            )
            tests_failed += 1
        else:
            tests_passed += 1

    except Exception as e:
        tests_failed += 1
        print_result(f"{name} Exception", {"error": str(e)})

    return tests_passed, tests_failed


async def test_products() -> Tuple[int, int]:
    """
    Exercise product/category/store-config/inventory MCP tools
    using admin login

    Behavior:
    - Log in as admin
    - For public endpoints (directory/countries, directory/currency):
        ✅ Expect a successful JSON response.
    - For admin-only endpoints (products, categories, store config, inventory):
        ✅ Expect either:
            - 401/403 (forbidden to customer) OR
            - 2xx success (if the environment has relaxed ACLs)
      Anything else is treated as a real failure.
    """
    print("\n" + "=" * 70)
    print("🧪 TEST SUITE: Catalog / Store / Inventory with CUSTOMER token")
    print("=" * 70)

    tests_passed = 0
    tests_failed = 0

    # ---- 1) Admin login and token wiring ----
    # Clear any existing tokens
    auth_tokens["customer"] = None
    auth_tokens["admin"] = None
    try:
        creds = AuthCredentials(username=ADMIN_USERNAME, password=ADMIN_PASSWORD)
        login_res = await admin_login(creds)
        print_result("Admin Login (catalog tests)", login_res)

        if isinstance(login_res, dict) and login_res.get("token"):
            auth_tokens["admin"] = login_res["token"]
            tests_passed += 1
        else:
            tests_failed += 1
            # If we can't log in, no point continuing
            print("\n⚠️  Admin login failed – skipping catalog tests.")
            print(f"📊 Catalog (admin token): {tests_passed} passed, {tests_failed} failed")
            return tests_passed, tests_failed
    except Exception as e:
        tests_failed += 1
        print_result("Admin Login (catalog tests) Exception", {"error": str(e)})
        print("\n⚠️  Admin login threw an exception – skipping catalog tests.")
        print(f"📊 Catalog (admin token): {tests_passed} passed, {tests_failed} failed")
        return tests_passed, tests_failed

    # ---- 1b) Also attempt a customer login and wire the token if available ----
    try:
        cust_creds = AuthCredentials(username=CUSTOMER_USERNAME, password=CUSTOMER_PASSWORD)
        cust_res = await customer_login(cust_creds)
        print_result("Customer Login (catalog tests)", cust_res)

        if isinstance(cust_res, dict) and cust_res.get("token"):
            auth_tokens["customer"] = cust_res["token"]
            tests_passed += 1
        else:
            # Customer login failed — count as a failed auth step but continue tests
            tests_failed += 1
            print("\n⚠️  Customer login failed – continuing without customer token.")
    except Exception as e:
        tests_failed += 1
        print_result("Customer Login (catalog tests) Exception", {"error": str(e)})
        print("\n⚠️  Customer login threw an exception – continuing without customer token.")

    # ------------------------------------------------------------------
    # 2) PRODUCTS (all admin-ACL; customer token should normally be denied)
    # ------------------------------------------------------------------
    # get_products
    tests_passed, tests_failed = await run_mcp_call_for_products(
        "Get Products (customer token vs admin-only)",
        get_products(page_size=5, current_page=1),
        is_admin_only=True,
        tests_passed=tests_passed,
        tests_failed=tests_failed,
    )

    # get_product_by_sku
    tests_passed, tests_failed = await run_mcp_call_for_products(
        f"Get Product by SKU {KNOWN_PRODUCT_SKU} (customer token vs admin-only)",
        get_product_by_sku(KNOWN_PRODUCT_SKU),
        is_admin_only=True,
        tests_passed=tests_passed,
        tests_failed=tests_failed,
    )

    # search_products
    tests_passed, tests_failed = await run_mcp_call_for_products(
        "Search Products by name (customer token vs admin-only)",
        search_products("shirt", page_size=5),
        is_admin_only=True,
        tests_passed=tests_passed,
        tests_failed=tests_failed,
    )

    # get_product_types
    tests_passed, tests_failed = await run_mcp_call_for_products(
        "Get Product Types (customer token vs admin-only)",
        get_product_types(),
        is_admin_only=True,
        tests_passed=tests_passed,
        tests_failed=tests_failed,
    )

    # get_product_attributes
    tests_passed, tests_failed = await run_mcp_call_for_products(
        "Get Product Attributes (customer token vs admin-only)",
        get_product_attributes(),
        is_admin_only=True,
        tests_passed=tests_passed,
        tests_failed=tests_failed,
    )

    #create_product
    tests_passed, tests_failed = await run_mcp_call_for_products(
        f"Create Product (customer token vs admin-only)",
        create_product(PRODUCTDATA),
        is_admin_only=True,
        tests_passed=tests_passed,
        tests_failed=tests_failed,
    )

    # update_product
    tests_passed, tests_failed = await run_mcp_call_for_products(
        f"Update Product (customer token vs admin-only)",
        update_product("12345-TEST-SKU-TO-DELETE", {"price": 99.99}),
        is_admin_only=True,
        tests_passed=tests_passed,
        tests_failed=tests_failed,
    )  


    # delete_product
    tests_passed, tests_failed = await run_mcp_call_for_products(
        f"Delete Product (customer token vs admin-only)",
        delete_product("12345-TEST-SKU-TO-DELETE"),
        is_admin_only=True,
        tests_passed=tests_passed,
        tests_failed=tests_failed,
    )

    # Print summary
    print(f"\n📊 Products (admin token): {tests_passed} passed, {tests_failed} failed")
    return tests_passed, tests_failed


async def main():
    """Run all tests"""
    print("\n" + "="*70)
    print("🚀 WebArena MCP Server - Direct Function Tests")
    print("="*70)
    print(f"📍 Base URL: {os.getenv('WEBARENA_BASE_URL', 'http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/')}")

    # Run test suites
    all_passed = 0
    all_failed = 0

   # Only run the public, no-auth suite
    passed, failed = await test_products()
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
    asyncio.run(main())
