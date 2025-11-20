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

get_store_config = webarena_mcp_server.get_store_config.fn
get_websites = webarena_mcp_server.get_websites.fn
get_store_views = webarena_mcp_server.get_store_views.fn
get_stock_status = webarena_mcp_server.get_stock_status.fn
check_product_salable = webarena_mcp_server.check_product_salable.fn
get_sources = webarena_mcp_server.get_sources.fn
get_stocks = webarena_mcp_server.get_stocks.fn

get_cms_pages = webarena_mcp_server.get_cms_pages.fn
get_cms_page = webarena_mcp_server.get_cms_page.fn
get_cms_blocks = webarena_mcp_server.get_cms_blocks.fn

get_tax_rates = webarena_mcp_server.get_tax_rates.fn
get_tax_classes = webarena_mcp_server.get_tax_classes.fn
get_tax_rules = webarena_mcp_server.get_tax_rules.fn

get_sales_rules = webarena_mcp_server.get_sales_rules.fn
get_sales_rule = webarena_mcp_server.get_sales_rule.fn
search_coupons = webarena_mcp_server.search_coupons.fn
#need create_coupon
#delete coupon?

#create sales rule 

# Import data models and tokens dict directly
AuthCredentials = webarena_mcp_server.AuthCredentials
CustomerData = webarena_mcp_server.CustomerData
CartItem = webarena_mcp_server.CartItem
auth_tokens = webarena_mcp_server.auth_tokens

# Credentials for catalog tests using customer token
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin1234"

# Known catalog fixtures (from sample data)
KNOWN_PRODUCT_SKU = "B075V9G9PM"   # backpack from Magento sample data
KNOWN_CATEGORY_ID = 2           # "Default Category" in a vanilla Magento install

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


async def run_mcp_call_for_admin(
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
      - Expect a normal JSON response (no "error" flag). Errors are FAIL.
    """
    try:
        result = await coro
        print_result(name, result)

        # Error path from make_request()
        if isinstance(result, dict) and result.get("error"):
            status = result.get("status_code")
            if is_admin_only and status in (401, 403):
                # Forbidden for customer, which is correct for admin-only APIs
                tests_passed += 1
            else:
                # Unexpected error or status
                tests_failed += 1
        else:
            # Non-error result (200 OK or equivalent)
            if is_admin_only:
                # Environment might allow catalog reads to customers – still OK
                tests_passed += 1
            else:
                # Public/customer API returning data as expected
                tests_passed += 1

    except Exception as e:
        tests_failed += 1
        print_result(f"{name} Exception", {"error": str(e)})

    return tests_passed, tests_failed

async def test_catalog_with_admin_token() -> Tuple[int, int]:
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

    # ---- 1) Customer login and token wiring ----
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

    # ------------------------------------------------------------------
    # 4) STORE CONFIG
    #    - storeConfigs / websites / storeViews → admin-only
    #    - directory/countries / directory/currency → anonymous (public)
    # ------------------------------------------------------------------
    # Admin-only store config bits: expect forbidden or success
    tests_passed, tests_failed = await run_mcp_call_for_admin(
        "Get Store Configs (customer token vs admin-only)",
        get_store_config(),
        is_admin_only=True,
        tests_passed=tests_passed,
        tests_failed=tests_failed,
    )

    tests_passed, tests_failed = await run_mcp_call_for_admin(
        "Get Websites (customer token vs admin-only)",
        get_websites(),
        is_admin_only=True,
        tests_passed=tests_passed,
        tests_failed=tests_failed,
    )

    tests_passed, tests_failed = await run_mcp_call_for_admin(
        "Get Store Views (customer token vs admin-only)",
        get_store_views(),
        is_admin_only=True,
        tests_passed=tests_passed,
        tests_failed=tests_failed,
    )

    # ------------------------------------------------------------------
    # 5) INVENTORY
    #    - stockStatuses & inventory/is-product-salable → admin-only
    # ------------------------------------------------------------------
    tests_passed, tests_failed = await run_mcp_call_for_admin(
        f"Get Stock Status for {KNOWN_PRODUCT_SKU} (customer token vs admin-only)",
        get_stock_status(KNOWN_PRODUCT_SKU),
        is_admin_only=True,
        tests_passed=tests_passed,
        tests_failed=tests_failed,
    )

    tests_passed, tests_failed = await run_mcp_call_for_admin(
        f"Check Product Salable for {KNOWN_PRODUCT_SKU} (customer token vs admin-only)",
        check_product_salable(KNOWN_PRODUCT_SKU, stock_id=1),
        is_admin_only=True,
        tests_passed=tests_passed,
        tests_failed=tests_failed,
    )

    # Get Sources
    tests_passed, tests_failed = await run_mcp_call_for_admin(
        "Get Sources (customer token vs admin-only)",
        get_sources(),
        is_admin_only=True,
        tests_passed=tests_passed,
        tests_failed=tests_failed,
    ) 

    #get Stocks
    tests_passed, tests_failed = await run_mcp_call_for_admin(
        "Get Stocks (customer token vs admin-only)",
        get_stocks(),
        is_admin_only=True,
        tests_passed=tests_passed,
        tests_failed=tests_failed,
    )

    #get cms pages
    tests_passed, tests_failed = await run_mcp_call_for_admin(
        "Get CMS Pages (customer token vs admin-only)",
        get_cms_pages(),
        is_admin_only=True,
        tests_passed=tests_passed,
        tests_failed=tests_failed,
    )

    #get cms page
    tests_passed, tests_failed = await run_mcp_call_for_admin(
        "Get CMS Page (customer token vs admin-only)",
        get_cms_page(1),
        is_admin_only=True,
        tests_passed=tests_passed,
        tests_failed=tests_failed,
    )

    #get cms blocks
    tests_passed, tests_failed = await run_mcp_call_for_admin(
        "Get CMS Blocks (customer token vs admin-only)",
        get_cms_blocks(),
        is_admin_only=True,
        tests_passed=tests_passed,
        tests_failed=tests_failed,
    )

    #get tax rates
    tests_passed, tests_failed = await run_mcp_call_for_admin(
        "Get Tax Rates (customer token vs admin-only)",
        get_tax_rates(),
        is_admin_only=True,
        tests_passed=tests_passed,
        tests_failed=tests_failed,
    )

    #get tax classes
    tests_passed, tests_failed = await run_mcp_call_for_admin(
        "Get Tax Classes (customer token vs admin-only)",
        get_tax_classes(),
        is_admin_only=True,
        tests_passed=tests_passed,
        tests_failed=tests_failed,
    )

    #get tax rules
    tests_passed, tests_failed = await run_mcp_call_for_admin(
        "Get Tax Rules (customer token vs admin-only)",
        get_tax_rules(),
        is_admin_only=True,
        tests_passed=tests_passed,
        tests_failed=tests_failed,
    )

    #get sales rules
    tests_passed, tests_failed = await run_mcp_call_for_admin(
        "Get Sales Rules (customer token vs admin-only)",
        get_sales_rules(),
        is_admin_only=True,
        tests_passed=tests_passed,
        tests_failed=tests_failed,
    )

    #get sales rule ID -- doesn't work bc we don't have any sales rule
    # tests_passed, tests_failed = await run_mcp_call_for_admin(  
    #     "Get Sales Rule (customer token vs admin-only)",
    #     get_sales_rule(1),
    #     is_admin_only=True,
    #     tests_passed=tests_passed,
    #     tests_failed=tests_failed,
    # )

    #search coupons
    tests_passed, tests_failed = await run_mcp_call_for_admin(
        "Search Coupons (customer token vs admin-only)",
        search_coupons(),
        is_admin_only=True,
        tests_passed=tests_passed,
        tests_failed=tests_failed,
    )

    # ------------------------------------------------------------------
    # Summary
    # ------------------------------------------------------------------
    print(f"\n📊 Catalog / Store / Inventory (customer token): {tests_passed} passed, {tests_failed} failed")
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
    passed, failed = await test_catalog_with_admin_token()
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
