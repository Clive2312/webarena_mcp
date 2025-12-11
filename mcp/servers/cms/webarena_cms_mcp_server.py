#!/usr/bin/env python3
"""
WebArena CMS (Magento 2) MCP Server - FastMCP implementation for E-commerce Content Management
Provides MCP functions for CMS pages, blocks, products, categories, customers, orders, and carts
"""

import os
import json
import httpx
from typing import Optional, Dict, Any, List
from fastmcp import FastMCP
from pydantic import BaseModel, Field

# Initialize FastMCP server
mcp = FastMCP("WebArena CMS (Magento 2) API Server")

# Configuration
BASE_URL = os.getenv("CMS_BASE_URL", "http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:7780")
API_PREFIX = "/rest/V1"
DEFAULT_TIMEOUT = 30.0

# Store authentication tokens
auth_tokens = {
    "admin_token": None,
    "customer_token": None,
}


# ============================================================================
# PYDANTIC MODELS
# ============================================================================

class CmsPageData(BaseModel):
    """CMS Page data for creation/update"""
    identifier: str = Field(description="URL key identifier")
    title: str = Field(description="Page title")
    content: Optional[str] = Field(default=None, description="Page content (HTML)")
    content_heading: Optional[str] = Field(default=None, description="Content heading")
    page_layout: str = Field(default="1column", description="Page layout: 1column, 2columns-left, 2columns-right, 3columns, empty")
    meta_title: Optional[str] = Field(default=None, description="Meta title for SEO")
    meta_keywords: Optional[str] = Field(default=None, description="Meta keywords")
    meta_description: Optional[str] = Field(default=None, description="Meta description")
    is_active: bool = Field(default=True, description="Whether page is active")


class CmsBlockData(BaseModel):
    """CMS Block data for creation/update"""
    identifier: str = Field(description="Block identifier")
    title: str = Field(description="Block title")
    content: Optional[str] = Field(default=None, description="Block content (HTML)")
    is_active: bool = Field(default=True, description="Whether block is active")


class ProductData(BaseModel):
    """Product data for creation/update"""
    sku: str = Field(description="Product SKU")
    name: str = Field(description="Product name")
    price: float = Field(description="Product price")
    status: int = Field(default=1, description="Product status: 1=Enabled, 2=Disabled")
    visibility: int = Field(default=4, description="Visibility: 1=Not visible, 2=Catalog, 3=Search, 4=Both")
    type_id: str = Field(default="simple", description="Product type: simple, configurable, grouped, bundle, virtual, downloadable")
    attribute_set_id: int = Field(default=4, description="Attribute set ID")
    weight: Optional[float] = Field(default=None, description="Product weight")
    description: Optional[str] = Field(default=None, description="Product description")
    short_description: Optional[str] = Field(default=None, description="Short description")


class CategoryData(BaseModel):
    """Category data for creation/update"""
    name: str = Field(description="Category name")
    parent_id: int = Field(default=2, description="Parent category ID (2 is default root)")
    is_active: bool = Field(default=True, description="Whether category is active")
    include_in_menu: bool = Field(default=True, description="Include in navigation menu")
    description: Optional[str] = Field(default=None, description="Category description")
    meta_title: Optional[str] = Field(default=None, description="Meta title")


class CustomerData(BaseModel):
    """Customer data for creation"""
    email: str = Field(description="Customer email")
    firstname: str = Field(description="First name")
    lastname: str = Field(description="Last name")
    password: Optional[str] = Field(default=None, description="Password (for creation)")
    group_id: int = Field(default=1, description="Customer group ID")
    store_id: int = Field(default=1, description="Store ID")
    website_id: int = Field(default=1, description="Website ID")


class AddressData(BaseModel):
    """Customer address data"""
    firstname: str = Field(description="First name")
    lastname: str = Field(description="Last name")
    street: List[str] = Field(description="Street address lines")
    city: str = Field(description="City")
    region: Optional[str] = Field(default=None, description="Region/State name")
    region_id: Optional[int] = Field(default=None, description="Region/State ID")
    postcode: str = Field(description="Postal/ZIP code")
    country_id: str = Field(description="Country code (e.g., US)")
    telephone: str = Field(description="Phone number")
    default_billing: bool = Field(default=False, description="Set as default billing")
    default_shipping: bool = Field(default=False, description="Set as default shipping")


class CartItemData(BaseModel):
    """Cart item data"""
    sku: str = Field(description="Product SKU")
    qty: int = Field(description="Quantity")


class OrderCommentData(BaseModel):
    """Order comment data"""
    comment: str = Field(description="Comment text")
    is_customer_notified: int = Field(default=0, description="Notify customer: 0=No, 1=Yes")
    is_visible_on_front: int = Field(default=0, description="Visible on frontend: 0=No, 1=Yes")


# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

async def make_request(
    method: str,
    endpoint: str,
    data: Optional[Dict[str, Any]] = None,
    params: Optional[Dict[str, Any]] = None,
    use_customer_token: bool = False,
) -> Dict[str, Any]:
    """Make HTTP request to Magento API"""
    url = f"{BASE_URL}{API_PREFIX}{endpoint}"
    headers = {"Content-Type": "application/json"}

    # Add authentication token
    token = auth_tokens["customer_token"] if use_customer_token else auth_tokens["admin_token"]
    if token:
        headers["Authorization"] = f"Bearer {token}"

    async with httpx.AsyncClient(timeout=DEFAULT_TIMEOUT) as client:
        try:
            response = await client.request(
                method=method,
                url=url,
                headers=headers,
                json=data,
                params=params
            )
            response.raise_for_status()

            if response.text:
                return response.json() if "application/json" in response.headers.get("content-type", "") else {"result": response.text}
            return {"success": True, "status_code": response.status_code}

        except httpx.HTTPStatusError as e:
            error_detail = e.response.text
            try:
                error_detail = e.response.json()
            except:
                pass
            return {
                "error": True,
                "status_code": e.response.status_code,
                "message": error_detail,
                "url": url
            }
        except Exception as e:
            return {"error": True, "message": str(e), "url": url}


# ============================================================================
# AUTHENTICATION ENDPOINTS
# ============================================================================

@mcp.tool()
async def admin_login(username: str, password: str) -> Dict[str, Any]:
    """
    Get admin token for API authentication.
    POST /V1/integration/admin/token
    """
    url = f"{BASE_URL}{API_PREFIX}/integration/admin/token"
    async with httpx.AsyncClient(timeout=DEFAULT_TIMEOUT) as client:
        try:
            response = await client.post(
                url,
                json={"username": username, "password": password},
                headers={"Content-Type": "application/json"}
            )
            response.raise_for_status()
            token = response.json()
            auth_tokens["admin_token"] = token
            return {"success": True, "message": "Admin token obtained", "token": token[:20] + "..."}
        except Exception as e:
            return {"error": True, "message": str(e)}


@mcp.tool()
async def customer_login(email: str, password: str) -> Dict[str, Any]:
    """
    Get customer token for API authentication.
    POST /V1/integration/customer/token
    """
    url = f"{BASE_URL}{API_PREFIX}/integration/customer/token"
    async with httpx.AsyncClient(timeout=DEFAULT_TIMEOUT) as client:
        try:
            response = await client.post(
                url,
                json={"username": email, "password": password},
                headers={"Content-Type": "application/json"}
            )
            response.raise_for_status()
            token = response.json()
            auth_tokens["customer_token"] = token
            return {"success": True, "message": "Customer token obtained", "token": token[:20] + "..."}
        except Exception as e:
            return {"error": True, "message": str(e)}


@mcp.tool()
async def set_admin_token(token: str) -> Dict[str, str]:
    """Set admin token directly"""
    auth_tokens["admin_token"] = token
    return {"message": "Admin token set"}


@mcp.tool()
async def set_customer_token(token: str) -> Dict[str, str]:
    """Set customer token directly"""
    auth_tokens["customer_token"] = token
    return {"message": "Customer token set"}


@mcp.tool()
async def clear_tokens() -> Dict[str, str]:
    """Clear all authentication tokens"""
    auth_tokens["admin_token"] = None
    auth_tokens["customer_token"] = None
    return {"message": "All tokens cleared"}


# ============================================================================
# CMS PAGE ENDPOINTS
# ============================================================================

@mcp.tool()
async def get_cms_page(page_id: int) -> Dict[str, Any]:
    """
    Get CMS page by ID
    GET /V1/cmsPage/:pageId
    """
    return await make_request("GET", f"/cmsPage/{page_id}")


@mcp.tool()
async def search_cms_pages(
    page_size: int = 20,
    current_page: int = 1,
    title: Optional[str] = None,
    identifier: Optional[str] = None,
    is_active: Optional[bool] = None
) -> Dict[str, Any]:
    """
    Search CMS pages
    GET /V1/cmsPage/search
    """
    params = {
        "searchCriteria[pageSize]": page_size,
        "searchCriteria[currentPage]": current_page
    }
    filter_idx = 0
    if title:
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][field]"] = "title"
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][value]"] = f"%{title}%"
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][condition_type]"] = "like"
        filter_idx += 1
    if identifier:
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][field]"] = "identifier"
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][value]"] = identifier
        filter_idx += 1
    if is_active is not None:
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][field]"] = "is_active"
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][value]"] = 1 if is_active else 0

    return await make_request("GET", "/cmsPage/search", params=params)


@mcp.tool()
async def create_cms_page(page: CmsPageData) -> Dict[str, Any]:
    """
    Create a new CMS page
    POST /V1/cmsPage
    """
    data = {
        "page": {
            "identifier": page.identifier,
            "title": page.title,
            "page_layout": page.page_layout,
            "active": page.is_active,
        }
    }
    if page.content:
        data["page"]["content"] = page.content
    if page.content_heading:
        data["page"]["content_heading"] = page.content_heading
    if page.meta_title:
        data["page"]["meta_title"] = page.meta_title
    if page.meta_keywords:
        data["page"]["meta_keywords"] = page.meta_keywords
    if page.meta_description:
        data["page"]["meta_description"] = page.meta_description

    return await make_request("POST", "/cmsPage", data)


@mcp.tool()
async def update_cms_page(page_id: int, page: CmsPageData) -> Dict[str, Any]:
    """
    Update a CMS page
    PUT /V1/cmsPage/:id
    """
    data = {
        "page": {
            "id": page_id,
            "identifier": page.identifier,
            "title": page.title,
            "page_layout": page.page_layout,
            "active": page.is_active,
        }
    }
    if page.content:
        data["page"]["content"] = page.content
    if page.content_heading:
        data["page"]["content_heading"] = page.content_heading

    return await make_request("PUT", f"/cmsPage/{page_id}", data)


@mcp.tool()
async def delete_cms_page(page_id: int) -> Dict[str, Any]:
    """
    Delete a CMS page
    DELETE /V1/cmsPage/:pageId
    """
    return await make_request("DELETE", f"/cmsPage/{page_id}")


# ============================================================================
# CMS BLOCK ENDPOINTS
# ============================================================================

@mcp.tool()
async def get_cms_block(block_id: int) -> Dict[str, Any]:
    """
    Get CMS block by ID
    GET /V1/cmsBlock/:blockId
    """
    return await make_request("GET", f"/cmsBlock/{block_id}")


@mcp.tool()
async def search_cms_blocks(
    page_size: int = 20,
    current_page: int = 1,
    title: Optional[str] = None,
    identifier: Optional[str] = None
) -> Dict[str, Any]:
    """
    Search CMS blocks
    GET /V1/cmsBlock/search
    """
    params = {
        "searchCriteria[pageSize]": page_size,
        "searchCriteria[currentPage]": current_page
    }
    filter_idx = 0
    if title:
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][field]"] = "title"
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][value]"] = f"%{title}%"
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][condition_type]"] = "like"
        filter_idx += 1
    if identifier:
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][field]"] = "identifier"
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][value]"] = identifier

    return await make_request("GET", "/cmsBlock/search", params=params)


@mcp.tool()
async def create_cms_block(block: CmsBlockData) -> Dict[str, Any]:
    """
    Create a new CMS block
    POST /V1/cmsBlock
    """
    data = {
        "block": {
            "identifier": block.identifier,
            "title": block.title,
            "active": block.is_active,
        }
    }
    if block.content:
        data["block"]["content"] = block.content

    return await make_request("POST", "/cmsBlock", data)


@mcp.tool()
async def update_cms_block(block_id: int, block: CmsBlockData) -> Dict[str, Any]:
    """
    Update a CMS block
    PUT /V1/cmsBlock/:id
    """
    data = {
        "block": {
            "id": block_id,
            "identifier": block.identifier,
            "title": block.title,
            "active": block.is_active,
        }
    }
    if block.content:
        data["block"]["content"] = block.content

    return await make_request("PUT", f"/cmsBlock/{block_id}", data)


@mcp.tool()
async def delete_cms_block(block_id: int) -> Dict[str, Any]:
    """
    Delete a CMS block
    DELETE /V1/cmsBlock/:blockId
    """
    return await make_request("DELETE", f"/cmsBlock/{block_id}")


# ============================================================================
# PRODUCT ENDPOINTS
# ============================================================================

@mcp.tool()
async def get_products(
    page_size: int = 20,
    current_page: int = 1,
    name: Optional[str] = None,
    sku: Optional[str] = None,
    status: Optional[int] = None,
    type_id: Optional[str] = None
) -> Dict[str, Any]:
    """
    Get list of products
    GET /V1/products
    """
    params = {
        "searchCriteria[pageSize]": page_size,
        "searchCriteria[currentPage]": current_page
    }
    filter_idx = 0
    if name:
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][field]"] = "name"
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][value]"] = f"%{name}%"
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][condition_type]"] = "like"
        filter_idx += 1
    if sku:
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][field]"] = "sku"
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][value]"] = sku
        filter_idx += 1
    if status is not None:
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][field]"] = "status"
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][value]"] = status
        filter_idx += 1
    if type_id:
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][field]"] = "type_id"
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][value]"] = type_id

    return await make_request("GET", "/products", params=params)


@mcp.tool()
async def get_product(sku: str) -> Dict[str, Any]:
    """
    Get product by SKU
    GET /V1/products/:sku
    """
    return await make_request("GET", f"/products/{sku}")


@mcp.tool()
async def create_product(product: ProductData) -> Dict[str, Any]:
    """
    Create a new product
    POST /V1/products
    """
    data = {
        "product": {
            "sku": product.sku,
            "name": product.name,
            "price": product.price,
            "status": product.status,
            "visibility": product.visibility,
            "type_id": product.type_id,
            "attribute_set_id": product.attribute_set_id,
        }
    }
    if product.weight is not None:
        data["product"]["weight"] = product.weight
    if product.description:
        data["product"]["custom_attributes"] = data["product"].get("custom_attributes", [])
        data["product"]["custom_attributes"].append({"attribute_code": "description", "value": product.description})
    if product.short_description:
        data["product"]["custom_attributes"] = data["product"].get("custom_attributes", [])
        data["product"]["custom_attributes"].append({"attribute_code": "short_description", "value": product.short_description})

    return await make_request("POST", "/products", data)


@mcp.tool()
async def update_product(sku: str, name: Optional[str] = None, price: Optional[float] = None, status: Optional[int] = None, description: Optional[str] = None) -> Dict[str, Any]:
    """
    Update a product
    PUT /V1/products/:sku
    """
    data = {"product": {"sku": sku}}
    if name:
        data["product"]["name"] = name
    if price is not None:
        data["product"]["price"] = price
    if status is not None:
        data["product"]["status"] = status
    if description:
        data["product"]["custom_attributes"] = [{"attribute_code": "description", "value": description}]

    return await make_request("PUT", f"/products/{sku}", data)


@mcp.tool()
async def delete_product(sku: str) -> Dict[str, Any]:
    """
    Delete a product
    DELETE /V1/products/:sku
    """
    return await make_request("DELETE", f"/products/{sku}")


@mcp.tool()
async def get_product_types() -> Dict[str, Any]:
    """
    Get available product types
    GET /V1/products/types
    """
    return await make_request("GET", "/products/types")


@mcp.tool()
async def get_product_attributes(attribute_set_id: int = 4) -> Dict[str, Any]:
    """
    Get product attributes for an attribute set
    GET /V1/products/attribute-sets/:attributeSetId/attributes
    """
    return await make_request("GET", f"/products/attribute-sets/{attribute_set_id}/attributes")


# ============================================================================
# CATEGORY ENDPOINTS
# ============================================================================

@mcp.tool()
async def get_categories(root_category_id: Optional[int] = None, depth: Optional[int] = None) -> Dict[str, Any]:
    """
    Get category tree
    GET /V1/categories
    """
    params = {}
    if root_category_id:
        params["rootCategoryId"] = root_category_id
    if depth:
        params["depth"] = depth
    return await make_request("GET", "/categories", params=params if params else None)


@mcp.tool()
async def get_category(category_id: int) -> Dict[str, Any]:
    """
    Get category by ID
    GET /V1/categories/:categoryId
    """
    return await make_request("GET", f"/categories/{category_id}")


@mcp.tool()
async def search_categories(
    page_size: int = 20,
    current_page: int = 1,
    name: Optional[str] = None
) -> Dict[str, Any]:
    """
    Search categories
    GET /V1/categories/list
    """
    params = {
        "searchCriteria[pageSize]": page_size,
        "searchCriteria[currentPage]": current_page
    }
    if name:
        params["searchCriteria[filter_groups][0][filters][0][field]"] = "name"
        params["searchCriteria[filter_groups][0][filters][0][value]"] = f"%{name}%"
        params["searchCriteria[filter_groups][0][filters][0][condition_type]"] = "like"

    return await make_request("GET", "/categories/list", params=params)


@mcp.tool()
async def create_category(category: CategoryData) -> Dict[str, Any]:
    """
    Create a new category
    POST /V1/categories
    """
    data = {
        "category": {
            "name": category.name,
            "parent_id": category.parent_id,
            "is_active": category.is_active,
            "include_in_menu": category.include_in_menu,
        }
    }
    if category.description:
        data["category"]["custom_attributes"] = [{"attribute_code": "description", "value": category.description}]
    if category.meta_title:
        data["category"]["custom_attributes"] = data["category"].get("custom_attributes", [])
        data["category"]["custom_attributes"].append({"attribute_code": "meta_title", "value": category.meta_title})

    return await make_request("POST", "/categories", data)


@mcp.tool()
async def update_category(category_id: int, name: Optional[str] = None, is_active: Optional[bool] = None, description: Optional[str] = None) -> Dict[str, Any]:
    """
    Update a category
    PUT /V1/categories/:id
    """
    data = {"category": {"id": category_id}}
    if name:
        data["category"]["name"] = name
    if is_active is not None:
        data["category"]["is_active"] = is_active
    if description:
        data["category"]["custom_attributes"] = [{"attribute_code": "description", "value": description}]

    return await make_request("PUT", f"/categories/{category_id}", data)


@mcp.tool()
async def delete_category(category_id: int) -> Dict[str, Any]:
    """
    Delete a category
    DELETE /V1/categories/:categoryId
    """
    return await make_request("DELETE", f"/categories/{category_id}")


@mcp.tool()
async def get_category_products(category_id: int) -> Dict[str, Any]:
    """
    Get products assigned to a category
    GET /V1/categories/:categoryId/products
    """
    return await make_request("GET", f"/categories/{category_id}/products")


@mcp.tool()
async def assign_product_to_category(category_id: int, sku: str, position: int = 0) -> Dict[str, Any]:
    """
    Assign product to category
    POST /V1/categories/:categoryId/products
    """
    data = {"productLink": {"sku": sku, "category_id": str(category_id), "position": position}}
    return await make_request("POST", f"/categories/{category_id}/products", data)


# ============================================================================
# CUSTOMER ENDPOINTS
# ============================================================================

@mcp.tool()
async def get_customers(
    page_size: int = 20,
    current_page: int = 1,
    email: Optional[str] = None,
    firstname: Optional[str] = None,
    lastname: Optional[str] = None
) -> Dict[str, Any]:
    """
    Search customers
    GET /V1/customers/search
    """
    params = {
        "searchCriteria[pageSize]": page_size,
        "searchCriteria[currentPage]": current_page
    }
    filter_idx = 0
    if email:
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][field]"] = "email"
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][value]"] = email
        filter_idx += 1
    if firstname:
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][field]"] = "firstname"
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][value]"] = f"%{firstname}%"
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][condition_type]"] = "like"
        filter_idx += 1
    if lastname:
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][field]"] = "lastname"
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][value]"] = f"%{lastname}%"
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][condition_type]"] = "like"

    return await make_request("GET", "/customers/search", params=params)


@mcp.tool()
async def get_customer(customer_id: int) -> Dict[str, Any]:
    """
    Get customer by ID
    GET /V1/customers/:customerId
    """
    return await make_request("GET", f"/customers/{customer_id}")


@mcp.tool()
async def get_current_customer() -> Dict[str, Any]:
    """
    Get current logged-in customer (requires customer token)
    GET /V1/customers/me
    """
    return await make_request("GET", "/customers/me", use_customer_token=True)


@mcp.tool()
async def create_customer(customer: CustomerData) -> Dict[str, Any]:
    """
    Create a new customer
    POST /V1/customers
    """
    data = {
        "customer": {
            "email": customer.email,
            "firstname": customer.firstname,
            "lastname": customer.lastname,
            "group_id": customer.group_id,
            "store_id": customer.store_id,
            "website_id": customer.website_id,
        }
    }
    if customer.password:
        data["password"] = customer.password

    return await make_request("POST", "/customers", data)


@mcp.tool()
async def update_customer(customer_id: int, firstname: Optional[str] = None, lastname: Optional[str] = None, email: Optional[str] = None) -> Dict[str, Any]:
    """
    Update customer
    PUT /V1/customers/:customerId
    """
    data = {"customer": {"id": customer_id}}
    if firstname:
        data["customer"]["firstname"] = firstname
    if lastname:
        data["customer"]["lastname"] = lastname
    if email:
        data["customer"]["email"] = email

    return await make_request("PUT", f"/customers/{customer_id}", data)


@mcp.tool()
async def delete_customer(customer_id: int) -> Dict[str, Any]:
    """
    Delete a customer
    DELETE /V1/customers/:customerId
    """
    return await make_request("DELETE", f"/customers/{customer_id}")


@mcp.tool()
async def get_customer_groups() -> Dict[str, Any]:
    """
    Get customer groups
    GET /V1/customerGroups/search
    """
    return await make_request("GET", "/customerGroups/search", params={"searchCriteria": ""})


# ============================================================================
# ORDER ENDPOINTS
# ============================================================================

@mcp.tool()
async def get_orders(
    page_size: int = 20,
    current_page: int = 1,
    status: Optional[str] = None,
    customer_email: Optional[str] = None
) -> Dict[str, Any]:
    """
    Get list of orders
    GET /V1/orders
    """
    params = {
        "searchCriteria[pageSize]": page_size,
        "searchCriteria[currentPage]": current_page
    }
    filter_idx = 0
    if status:
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][field]"] = "status"
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][value]"] = status
        filter_idx += 1
    if customer_email:
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][field]"] = "customer_email"
        params[f"searchCriteria[filter_groups][{filter_idx}][filters][0][value]"] = customer_email

    return await make_request("GET", "/orders", params=params)


@mcp.tool()
async def get_order(order_id: int) -> Dict[str, Any]:
    """
    Get order by ID
    GET /V1/orders/:id
    """
    return await make_request("GET", f"/orders/{order_id}")


@mcp.tool()
async def get_order_status(order_id: int) -> Dict[str, Any]:
    """
    Get order status
    GET /V1/orders/:id/statuses
    """
    return await make_request("GET", f"/orders/{order_id}/statuses")


@mcp.tool()
async def cancel_order(order_id: int) -> Dict[str, Any]:
    """
    Cancel an order
    POST /V1/orders/:id/cancel
    """
    return await make_request("POST", f"/orders/{order_id}/cancel")


@mcp.tool()
async def hold_order(order_id: int) -> Dict[str, Any]:
    """
    Put order on hold
    POST /V1/orders/:id/hold
    """
    return await make_request("POST", f"/orders/{order_id}/hold")


@mcp.tool()
async def unhold_order(order_id: int) -> Dict[str, Any]:
    """
    Release order from hold
    POST /V1/orders/:id/unhold
    """
    return await make_request("POST", f"/orders/{order_id}/unhold")


@mcp.tool()
async def add_order_comment(order_id: int, comment: OrderCommentData) -> Dict[str, Any]:
    """
    Add comment to order
    POST /V1/orders/:id/comments
    """
    data = {
        "statusHistory": {
            "comment": comment.comment,
            "is_customer_notified": comment.is_customer_notified,
            "is_visible_on_front": comment.is_visible_on_front,
        }
    }
    return await make_request("POST", f"/orders/{order_id}/comments", data)


@mcp.tool()
async def get_order_comments(order_id: int) -> Dict[str, Any]:
    """
    Get order comments
    GET /V1/orders/:id/comments
    """
    return await make_request("GET", f"/orders/{order_id}/comments")


@mcp.tool()
async def send_order_email(order_id: int) -> Dict[str, Any]:
    """
    Send order confirmation email
    POST /V1/orders/:id/emails
    """
    return await make_request("POST", f"/orders/{order_id}/emails")


# ============================================================================
# INVOICE ENDPOINTS
# ============================================================================

@mcp.tool()
async def get_invoices(page_size: int = 20, current_page: int = 1) -> Dict[str, Any]:
    """
    Get list of invoices
    GET /V1/invoices
    """
    params = {
        "searchCriteria[pageSize]": page_size,
        "searchCriteria[currentPage]": current_page
    }
    return await make_request("GET", "/invoices", params=params)


@mcp.tool()
async def get_invoice(invoice_id: int) -> Dict[str, Any]:
    """
    Get invoice by ID
    GET /V1/invoices/:id
    """
    return await make_request("GET", f"/invoices/{invoice_id}")


# ============================================================================
# CART ENDPOINTS
# ============================================================================

@mcp.tool()
async def create_cart() -> Dict[str, Any]:
    """
    Create a new cart (admin)
    POST /V1/carts/
    """
    return await make_request("POST", "/carts/")


@mcp.tool()
async def create_guest_cart() -> Dict[str, Any]:
    """
    Create a new guest cart
    POST /V1/guest-carts
    """
    return await make_request("POST", "/guest-carts")


@mcp.tool()
async def get_cart(cart_id: int) -> Dict[str, Any]:
    """
    Get cart by ID
    GET /V1/carts/:cartId
    """
    return await make_request("GET", f"/carts/{cart_id}")


@mcp.tool()
async def get_guest_cart(cart_id: str) -> Dict[str, Any]:
    """
    Get guest cart by ID
    GET /V1/guest-carts/:cartId
    """
    return await make_request("GET", f"/guest-carts/{cart_id}")


@mcp.tool()
async def get_my_cart() -> Dict[str, Any]:
    """
    Get current customer's cart (requires customer token)
    GET /V1/carts/mine
    """
    return await make_request("GET", "/carts/mine", use_customer_token=True)


@mcp.tool()
async def add_item_to_cart(cart_id: int, item: CartItemData) -> Dict[str, Any]:
    """
    Add item to cart
    POST /V1/carts/:cartId/items
    """
    data = {
        "cartItem": {
            "sku": item.sku,
            "qty": item.qty,
            "quote_id": str(cart_id)
        }
    }
    return await make_request("POST", f"/carts/{cart_id}/items", data)


@mcp.tool()
async def add_item_to_guest_cart(cart_id: str, item: CartItemData) -> Dict[str, Any]:
    """
    Add item to guest cart
    POST /V1/guest-carts/:cartId/items
    """
    data = {
        "cartItem": {
            "sku": item.sku,
            "qty": item.qty,
            "quote_id": cart_id
        }
    }
    return await make_request("POST", f"/guest-carts/{cart_id}/items", data)


@mcp.tool()
async def search_carts(page_size: int = 20, current_page: int = 1) -> Dict[str, Any]:
    """
    Search carts
    GET /V1/carts/search
    """
    params = {
        "searchCriteria[pageSize]": page_size,
        "searchCriteria[currentPage]": current_page
    }
    return await make_request("GET", "/carts/search", params=params)


# ============================================================================
# STORE ENDPOINTS
# ============================================================================

@mcp.tool()
async def get_store_configs() -> Dict[str, Any]:
    """
    Get store configurations
    GET /V1/store/storeConfigs
    """
    return await make_request("GET", "/store/storeConfigs")


@mcp.tool()
async def get_store_groups() -> Dict[str, Any]:
    """
    Get store groups
    GET /V1/store/storeGroups
    """
    return await make_request("GET", "/store/storeGroups")


@mcp.tool()
async def get_store_views() -> Dict[str, Any]:
    """
    Get store views
    GET /V1/store/storeViews
    """
    return await make_request("GET", "/store/storeViews")


@mcp.tool()
async def get_websites() -> Dict[str, Any]:
    """
    Get websites
    GET /V1/store/websites
    """
    return await make_request("GET", "/store/websites")


# Run the MCP server
if __name__ == "__main__":
    mcp.run()
