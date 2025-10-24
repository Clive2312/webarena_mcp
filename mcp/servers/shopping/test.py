#!/usr/bin/env python3
"""
Simple direct test script for WebArena MCP Server
Tests the server functions without using the MCP protocol
"""

import asyncio
import json
import sys
import os
import time

# Add parent directory to path to import the server
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import the functions directly from the server
import webarena_mcp_server

# These are wrapped by @mcp.tool(), so we need to extract the underlying functions
customer_login = webarena_mcp_server.customer_login.fn
admin_login = webarena_mcp_server.admin_login.fn
customer_logout = webarena_mcp_server.customer_logout.fn
customer_register = webarena_mcp_server.customer_register.fn
check_email_available = webarena_mcp_server.check_email_available.fn
get_current_customer = webarena_mcp_server.get_current_customer.fn
get_products = webarena_mcp_server.get_products.fn
get_product_by_sku = webarena_mcp_server.get_product_by_sku.fn
search_products = webarena_mcp_server.search_products.fn
get_product_types = webarena_mcp_server.get_product_types.fn
get_product_attributes = webarena_mcp_server.get_product_attributes.fn
get_categories = webarena_mcp_server.get_categories.fn
get_category = webarena_mcp_server.get_category.fn
create_cart = webarena_mcp_server.create_cart.fn
create_guest_cart = webarena_mcp_server.create_guest_cart.fn
get_cart = webarena_mcp_server.get_cart.fn
add_to_cart = webarena_mcp_server.add_to_cart.fn
get_cart_items = webarena_mcp_server.get_cart_items.fn
get_cart_totals = webarena_mcp_server.get_cart_totals.fn
apply_coupon = webarena_mcp_server.apply_coupon.fn
remove_coupon = webarena_mcp_server.remove_coupon.fn
get_store_config = webarena_mcp_server.get_store_config.fn
get_websites = webarena_mcp_server.get_websites.fn
get_store_views = webarena_mcp_server.get_store_views.fn
get_countries = webarena_mcp_server.get_countries.fn
get_currency = webarena_mcp_server.get_currency.fn
get_stock_status = webarena_mcp_server.get_stock_status.fn
check_product_salable = webarena_mcp_server.check_product_salable.fn
set_auth_token = webarena_mcp_server.set_auth_token.fn
get_current_tokens = webarena_mcp_server.get_current_tokens.fn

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


async def test_basic_apis():
    """Test basic API calls that don't require authentication"""
    print("\n" + "="*70)
    print("🧪 TEST SUITE 1: Basic APIs (No Authentication Required)")
    print("="*70)

    tests_passed = 0
    tests_failed = 0

    # Test 1: Get products
    try:
        result = await get_products(page_size=3, current_page=1)
        print_result("Get Products", result)
        if not isinstance(result, dict) or not result.get("error"):
            tests_passed += 1
        else:
            tests_failed += 1
    except Exception as e:
        print(f"❌ Exception: {e}")
        tests_failed += 1

    # Test 2: Get categories
    try:
        result = await get_categories()
        print_result("Get Categories", result)
        if not isinstance(result, dict) or not result.get("error"):
            tests_passed += 1
        else:
            tests_failed += 1
    except Exception as e:
        print(f"❌ Exception: {e}")
        tests_failed += 1

    # Test 3: Get store configuration
    try:
        result = await get_store_config()
        print_result("Get Store Config", result)
        if not isinstance(result, dict) or not result.get("error"):
            tests_passed += 1
        else:
            tests_failed += 1
    except Exception as e:
        print(f"❌ Exception: {e}")
        tests_failed += 1

    # Test 4: Get countries
    try:
        result = await get_countries()
        print_result("Get Countries", result, truncate=300)
        if not isinstance(result, dict) or not result.get("error"):
            tests_passed += 1
        else:
            tests_failed += 1
    except Exception as e:
        print(f"❌ Exception: {e}")
        tests_failed += 1

    # Test 5: Get websites
    try:
        result = await get_websites()
        print_result("Get Websites", result)
        if not isinstance(result, dict) or not result.get("error"):
            tests_passed += 1
        else:
            tests_failed += 1
    except Exception as e:
        print(f"❌ Exception: {e}")
        tests_failed += 1

    print(f"\n📊 Basic APIs: {tests_passed} passed, {tests_failed} failed")
    return tests_passed, tests_failed


async def test_guest_cart():
    """Test guest cart operations"""
    print("\n" + "="*70)
    print("🧪 TEST SUITE 2: Guest Cart Operations")
    print("="*70)

    tests_passed = 0
    tests_failed = 0

    # Test 1: Create guest cart
    cart_id = None
    try:
        result = await create_guest_cart()
        print_result("Create Guest Cart", result)

        # Extract cart ID from result
        if isinstance(result, str):
            cart_id = result.strip('"')
            tests_passed += 1
        elif isinstance(result, dict) and not result.get("error"):
            cart_id = result
            tests_passed += 1
        else:
            tests_failed += 1
            print("⚠️  Failed to create guest cart, skipping remaining tests")
            return tests_passed, tests_failed

        print(f"📝 Guest Cart ID: {cart_id}")

    except Exception as e:
        print(f"❌ Exception: {e}")
        tests_failed += 1
        return tests_passed, tests_failed

    # Test 2: Get a product SKU to add to cart
    try:
        products = await get_products(page_size=1)
        if "items" in products and len(products["items"]) > 0:
            test_sku = products["items"][0]["sku"]
            print(f"📦 Using product SKU: {test_sku}")

            # Note: Guest cart operations would need additional implementation
            # in the MCP server to properly handle guest cart items
            tests_passed += 1
        else:
            print("⚠️  No products found")
            tests_failed += 1

    except Exception as e:
        print(f"❌ Exception: {e}")
        tests_failed += 1

    print(f"\n📊 Guest Cart: {tests_passed} passed, {tests_failed} failed")
    return tests_passed, tests_failed


async def test_customer_auth():
    """Test customer authentication flow"""
    print("\n" + "="*70)
    print("🧪 TEST SUITE 3: Customer Authentication")
    print("="*70)

    tests_passed = 0
    tests_failed = 0

    # Generate unique email
    test_email = f"test_{int(time.time())}@example.com"
    test_password = "TestPassword123!"

    # Test 1: Check email availability
    try:
        result = await check_email_available(test_email)
        print_result(f"Check Email Available: {test_email}", result)
        if not isinstance(result, dict) or not result.get("error"):
            tests_passed += 1
        else:
            tests_failed += 1
    except Exception as e:
        print(f"❌ Exception: {e}")
        tests_failed += 1

    # Test 2: Register customer
    try:
        customer = CustomerData(
            email=test_email,
            firstname="Test",
            lastname="User",
            password=test_password,
            website_id=1,
            store_id=1,
            group_id=1
        )
        result = await customer_register(customer)
        print_result("Register Customer", result)
        if not isinstance(result, dict) or not result.get("error"):
            tests_passed += 1
        else:
            tests_failed += 1
    except Exception as e:
        print(f"❌ Exception: {e}")
        tests_failed += 1

    # Test 3: Login
    try:
        creds = AuthCredentials(username=test_email, password=test_password)
        result = await customer_login(creds)
        print_result("Customer Login", result)
        if "token" in result:
            tests_passed += 1
            print(f"🔑 Token received: {result['token'][:20]}...")

            # Test 4: Get current customer
            try:
                result = await get_current_customer()
                print_result("Get Current Customer", result)
                if not isinstance(result, dict) or not result.get("error"):
                    tests_passed += 1
                else:
                    tests_failed += 1
            except Exception as e:
                print(f"❌ Exception: {e}")
                tests_failed += 1

            # Test 5: Logout
            try:
                result = await customer_logout()
                print_result("Customer Logout", result)
                if not isinstance(result, dict) or not result.get("error"):
                    tests_passed += 1
                else:
                    tests_failed += 1
            except Exception as e:
                print(f"❌ Exception: {e}")
                tests_failed += 1
        else:
            tests_failed += 1

    except Exception as e:
        print(f"❌ Exception: {e}")
        tests_failed += 1

    print(f"\n📊 Customer Auth: {tests_passed} passed, {tests_failed} failed")
    return tests_passed, tests_failed


async def test_product_search():
    """Test product search functionality"""
    print("\n" + "="*70)
    print("🧪 TEST SUITE 4: Product Search")
    print("="*70)

    tests_passed = 0
    tests_failed = 0

    # Test 1: Search products
    try:
        result = await search_products("shirt", page_size=5)
        print_result("Search Products: 'shirt'", result)
        if not isinstance(result, dict) or not result.get("error"):
            tests_passed += 1
        else:
            tests_failed += 1
    except Exception as e:
        print(f"❌ Exception: {e}")
        tests_failed += 1

    # Test 2: Get product types
    try:
        result = await get_product_types()
        print_result("Get Product Types", result)
        if not isinstance(result, dict) or not result.get("error"):
            tests_passed += 1
        else:
            tests_failed += 1
    except Exception as e:
        print(f"❌ Exception: {e}")
        tests_failed += 1

    # Test 3: Get product attributes
    try:
        result = await get_product_attributes()
        print_result("Get Product Attributes", result, truncate=300)
        if not isinstance(result, dict) or not result.get("error"):
            tests_passed += 1
        else:
            tests_failed += 1
    except Exception as e:
        print(f"❌ Exception: {e}")
        tests_failed += 1

    print(f"\n📊 Product Search: {tests_passed} passed, {tests_failed} failed")
    return tests_passed, tests_failed


async def test_authenticated_cart():
    """Test authenticated cart operations with default customer"""
    print("\n" + "="*70)
    print("🧪 TEST SUITE 5: Authenticated Cart Operations")
    print("="*70)

    tests_passed = 0
    tests_failed = 0

    # Try to login with a default Magento customer
    try:
        creds = AuthCredentials(
            username="roni_cost@example.com",  # Default Magento sample data
            password="roni_cost@example.com"
        )
        result = await customer_login(creds)
        print_result("Customer Login (Sample User)", result)

        if "error" in result:
            print("⚠️  Sample customer not found. Skipping authenticated tests.")
            print("    You may need to install Magento sample data or create a test customer.")
            return tests_passed, tests_failed

        if "token" in result:
            tests_passed += 1

            # Test create cart
            try:
                result = await create_cart()
                print_result("Create Customer Cart", result)
                if not isinstance(result, dict) or not result.get("error"):
                    tests_passed += 1
                else:
                    tests_failed += 1
            except Exception as e:
                print(f"❌ Exception: {e}")
                tests_failed += 1

            # Test get cart
            try:
                result = await get_cart()
                print_result("Get Customer Cart", result, truncate=400)
                if not isinstance(result, dict) or not result.get("error"):
                    tests_passed += 1
                else:
                    tests_failed += 1
            except Exception as e:
                print(f"❌ Exception: {e}")
                tests_failed += 1

            # Logout
            try:
                result = await customer_logout()
                print_result("Customer Logout", result)
                if not isinstance(result, dict) or not result.get("error"):
                    tests_passed += 1
                else:
                    tests_failed += 1
            except Exception as e:
                print(f"❌ Exception: {e}")
                tests_failed += 1

    except Exception as e:
        print(f"❌ Exception: {e}")
        tests_failed += 1

    print(f"\n📊 Authenticated Cart: {tests_passed} passed, {tests_failed} failed")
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

    # Test Suite 1: Basic APIs
    passed, failed = await test_basic_apis()
    all_passed += passed
    all_failed += failed

    # Test Suite 2: Guest Cart
    passed, failed = await test_guest_cart()
    all_passed += passed
    all_failed += failed

    # Test Suite 3: Product Search
    passed, failed = await test_product_search()
    all_passed += passed
    all_failed += failed

    # Test Suite 4: Customer Auth
    passed, failed = await test_customer_auth()
    all_passed += passed
    all_failed += failed

    # Test Suite 5: Authenticated Cart
    passed, failed = await test_authenticated_cart()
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