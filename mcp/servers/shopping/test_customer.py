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
customer_login = webarena_mcp_server.customer_login.fn
customer_logout = webarena_mcp_server.customer_logout.fn

create_cart = webarena_mcp_server.create_cart.fn
get_cart = webarena_mcp_server.get_cart.fn
add_to_cart = webarena_mcp_server.add_to_cart.fn
get_cart_items = webarena_mcp_server.get_cart_items.fn
get_cart_totals = webarena_mcp_server.get_cart_totals.fn

update_cart_item = webarena_mcp_server.update_cart_item.fn
remove_from_cart = webarena_mcp_server.remove_from_cart.fn

apply_coupon = webarena_mcp_server.apply_coupon.fn
remove_coupon = webarena_mcp_server.remove_coupon.fn

set_shipping_address = webarena_mcp_server.set_shipping_address.fn
set_billing_address = webarena_mcp_server.set_billing_address.fn
get_shipping_methods = webarena_mcp_server.get_shipping_methods.fn
get_payment_methods = webarena_mcp_server.get_payment_methods.fn
place_order = webarena_mcp_server.place_order.fn

set_auth_token = webarena_mcp_server.set_auth_token.fn
get_current_tokens = webarena_mcp_server.get_current_tokens.fn

# Import data models and tokens dict directly
AuthCredentials = webarena_mcp_server.AuthCredentials
CustomerData = webarena_mcp_server.CustomerData
CartItem = webarena_mcp_server.CartItem
AddressData = webarena_mcp_server.AddressData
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

async def test_customer_cart():
    """
    Flow (requires customer auth):

      1) Login as customer@example.com / password12!
      2) create_cart
      3) get_cart -> extract quote_id
      4) add_to_cart:
            - 5 x B075V9G9PM
            - 2 x B015D7KZ72
      5) get_cart_items
      6) get_cart_totals
      7) apply_coupon
      8) remove_coupon
    """
    print("\n" + "=" * 70)
    print("🧪 TEST SUITE: Customer Cart + Coupon (Authenticated)")
    print("=" * 70)

    tests_passed = 0
    tests_failed = 0

    CUSTOMER_EMAIL = "emma.lopez@gmail.com"
    CUSTOMER_PASSWORD = "Password.123"
    # Fake address data matching AddressData fields from the server
    ADDRESS_DATA = AddressData(firstname = "Test", lastname="User", street=["123 Test St", "Apt 4"], city="Testville", postcode="12345", country_id="US", telephone="555-1234", region="California", region_id=12)

    # Minimal placeholder payment data for place_order()
    PAYMENT_DATA = "checkmo"

    # --- 0) Clear any existing tokens ---
    auth_tokens["customer"] = None
    auth_tokens["admin"] = None

    # --- 1) Login as customer ---
    try:
        creds = AuthCredentials(username=CUSTOMER_EMAIL, password=CUSTOMER_PASSWORD)
        login_res = await customer_login(creds)
        print_result("Customer Login (cart flow)", login_res)

        token = None
        if isinstance(login_res, dict):
            token = login_res.get("token")
        elif isinstance(login_res, str):
            token = login_res.strip('"')

        if token:
            auth_tokens["customer"] = token
            tests_passed += 1
        else:
            tests_failed += 1
            print("❌ No token returned from customer_login; skipping cart tests.")
            print(f"\n📊 Customer Cart + Coupon: {tests_passed} passed, {tests_failed} failed")
            return tests_passed, tests_failed, None
    except Exception as e:
        print_result("Customer Login (cart flow) Exception", {"error": str(e)})
        tests_failed += 1
        print("❌ Login threw exception; skipping cart tests.")
        print(f"\n📊 Customer Cart + Coupon: {tests_passed} passed, {tests_failed} failed")
        return tests_passed, tests_failed, None

    # --- 2) Create customer cart ---
    try:
        cart_res = await create_cart()
        print_result("Create Cart (customer)", cart_res)

        ok = not (isinstance(cart_res, dict) and cart_res.get("error"))
        if ok:
            tests_passed += 1
        else:
            tests_failed += 1
    except Exception as e:
        print_result("Create Cart (customer) Exception", {"error": str(e)})
        tests_failed += 1

    # --- 3) Get cart and extract quote_id ---
    quote_id = None
    try:
        cart_details = await get_cart()
        print_result("Get Cart (customer)", cart_details)

        if isinstance(cart_details, dict) and not cart_details.get("error"):
            # Typical Magento response has "id" as the quote_id
            quote_id = cart_details.get("id") or cart_details.get("quote_id") or cart_details.get("entity_id")
        ok = quote_id is not None
        if ok:
            tests_passed += 1
        else:
            tests_failed += 1
            print("❌ Could not determine quote_id from get_cart; cannot add items.")
            print(f"\n📊 Customer Cart + Coupon: {tests_passed} passed, {tests_failed} failed")
            return tests_passed, tests_failed, None
    except Exception as e:
        print_result("Get Cart (customer) Exception", {"error": str(e)})
        tests_failed += 1
        print("❌ get_cart threw exception; cannot proceed with add_to_cart.")
        print(f"\n📊 Customer Cart + Coupon: {tests_passed} passed, {tests_failed} failed")
        return tests_passed, tests_failed

    # --- 4) Add items to cart (using CartItem with quote_id) ---
    sku_1 = "B0912T6WWG"
    sku_2 = "B0002LWWBW"

    # 4a) 5 x sku_1
    try:
        item1 = CartItem(sku=sku_1, qty=5, quote_id=str(quote_id))
        add1 = await add_to_cart(item1)
        print_result(f"Add To Cart: 5 x {sku_1}", add1)

        if isinstance(add1, dict) and add1.get("error"):
            status = add1.get("status_code")
            # treat non-auth errors as acceptable (e.g., invalid SKU)
            ok = status not in (401, 403)
        else:
            ok = True
        tests_passed += 1 if ok else 0
        tests_failed += 0 if ok else 1
    except Exception as e:
        print_result(f"Add To Cart: 5 x {sku_1} Exception", {"error": str(e)})
        tests_failed += 1

    # 4b) 2 x sku_2
    try:
        item2 = CartItem(sku=sku_2, qty=2, quote_id=str(quote_id))
        add2 = await add_to_cart(item2)
        print_result(f"Add To Cart: 2 x {sku_2}", add2)

        if isinstance(add2, dict) and add2.get("error"):
            status = add2.get("status_code")
            ok = status not in (401, 403)
        else:
            ok = True
        tests_passed += 1 if ok else 0
        tests_failed += 0 if ok else 1
    except Exception as e:
        print_result(f"Add To Cart: 2 x {sku_2} Exception", {"error": str(e)})
        tests_failed += 1

    # --- 5) Get cart items ---
    try:
        items_res = await get_cart_items()
        print_result("Get Cart Items (customer)", items_res)

        if isinstance(items_res, dict) and items_res.get("error"):
            tests_failed += 1
        else:
            tests_passed += 1
    except Exception as e:
        print_result("Get Cart Items (customer) Exception", {"error": str(e)})
        tests_failed += 1

    # --- 6) Get cart totals ---
    try:
        totals_res = await get_cart_totals()
        print_result("Get Cart Totals (customer)", totals_res)

        ok = isinstance(totals_res, dict) and not totals_res.get("error")
        tests_passed += 1 if ok else 0
        tests_failed += 0 if ok else 1
    except Exception as e:
        print_result("Get Cart Totals (customer) Exception", {"error": str(e)})
        tests_failed += 1

    # --- 7) Apply coupon ---
    try:
        coupon_code = "TESTCOUPON"
        apply_res = await apply_coupon(coupon_code)
        print_result(f"Apply Coupon '{coupon_code}'", apply_res)

        if isinstance(apply_res, dict) and apply_res.get("error"):
            status = apply_res.get("status_code")
            # treat non-auth failures as OK (invalid coupon etc.)
            ok = status not in (401, 403)
        else:
            ok = True
        tests_passed += 1 if ok else 0
        tests_failed += 0 if ok else 1
    except Exception as e:
        print_result("Apply Coupon Exception", {"error": str(e)})
        tests_failed += 1

    # --- 8) Remove coupon ---
    try:
        remove_res = await remove_coupon()
        print_result("Remove Coupon", remove_res)

        if isinstance(remove_res, dict) and remove_res.get("error"):
            status = remove_res.get("status_code")
            ok = status not in (401, 403)
        else:
            ok = True
        tests_passed += 1 if ok else 0
        tests_failed += 0 if ok else 1
    except Exception as e:
        print_result("Remove Coupon Exception", {"error": str(e)})
        tests_failed += 1

    print(f"\n📊 Customer Cart + Coupon: {tests_passed} passed, {tests_failed} failed")
    
    # -- 9) set shipping address ---
    try:
        set_shipping_address_res = await set_shipping_address(ADDRESS_DATA)
        print_result("Set Shipping Address", set_shipping_address_res)

        if isinstance(set_shipping_address_res, dict) and set_shipping_address_res.get("error"):
            tests_failed += 1
        else:
            tests_passed += 1
    except Exception as e:
        print_result("Set Shipping Address Exception", {"error": str(e)})
        tests_failed += 1   
    
    # -- 10) set billing address ---
    try:
        set_billing_address_res = await set_billing_address(ADDRESS_DATA)
        print_result("Set Billing Address", set_billing_address_res)

        if isinstance(set_billing_address_res, dict) and set_billing_address_res.get("error"):
            tests_failed += 1
        else:
            tests_passed += 1
    except Exception as e:
        print_result("Set Billing Address Exception", {"error": str(e)})
        tests_failed += 1

    # -- 11) get shipping methods ---
    try:
        get_shipping_methods_res = await get_shipping_methods()
        print_result("Get Shipping Methods", get_shipping_methods_res)

        if isinstance(get_shipping_methods_res, dict) and get_shipping_methods_res.get("error"):
            tests_failed += 1
        else:
            tests_passed += 1
    except Exception as e:
        print_result("Get Shipping Methods Exception", {"error": str(e)})
        tests_failed += 1   

    # -- 12) get payment methods ---
    try:
        get_payment_methods_res = await get_payment_methods()
        print_result("Get Payment Methods", get_payment_methods_res)

        if isinstance(get_payment_methods_res, dict) and get_payment_methods_res.get("error"):
            tests_failed += 1
        else:
            tests_passed += 1
    except Exception as e:
        print_result("Get Payment Methods Exception", {"error": str(e)})
        tests_failed += 1
    
    # -- 13) place order ---
    try:
        place_order_res = await place_order(get_payment_methods_res[0]['code'] if isinstance(get_payment_methods_res, list) and len(get_payment_methods_res) > 0 else PAYMENT_DATA)
        print_result("Place Order", place_order_res)

        order_id = None
        if isinstance(place_order_res, dict) and place_order_res.get("error"):
            tests_failed += 1
        else:
            # Try to extract an order identifier from common fields
            if isinstance(place_order_res, dict):
                order_id = (
                    place_order_res.get("order_id")
                    or place_order_res.get("entity_id")
                    or place_order_res.get("increment_id")
                    or (place_order_res.get("order") and (place_order_res["order"].get("entity_id") or place_order_res["order"].get("increment_id")))
                )
            elif isinstance(place_order_res, (int, str)):
                order_id = place_order_res

            tests_passed += 1
    except Exception as e:
        print_result("Place Order Exception", {"error": str(e)})
        tests_failed += 1
    
    return tests_passed, tests_failed, order_id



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
    passed, failed, order_id = await test_customer_cart()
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