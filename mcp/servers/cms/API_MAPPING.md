# CMS (Magento 2) MCP Server API Mapping

This document maps each MCP function in `webarena_cms_mcp_server.py` to the corresponding backend Magento 2 source code location.

**Backend Source Base Path:** `/mnt/data/code/images/cms/merged/var/www/magento2/vendor/magento/`

---

## Authentication Endpoints

| MCP Function | API Endpoint | Backend Module | webapi.xml Line |
|-------------|--------------|----------------|-----------------|
| `admin_login` | POST /V1/integration/admin/token | module-integration | etc/webapi.xml:10 |
| `customer_login` | POST /V1/integration/customer/token | module-integration | etc/webapi.xml:17 |
| `set_admin_token` | N/A (client-side) | N/A | N/A |
| `set_customer_token` | N/A (client-side) | N/A | N/A |
| `clear_tokens` | N/A (client-side) | N/A | N/A |

**Service Classes:**
- Admin token: `Magento\Integration\Api\AdminTokenServiceInterface::createAdminAccessToken`
- Customer token: `Magento\Integration\Api\CustomerTokenServiceInterface::createCustomerAccessToken`

---

## CMS Page Endpoints

| MCP Function | API Endpoint | Backend Module | webapi.xml Line |
|-------------|--------------|----------------|-----------------|
| `get_cms_page` | GET /V1/cmsPage/:pageId | module-cms | etc/webapi.xml:11 |
| `search_cms_pages` | GET /V1/cmsPage/search | module-cms | etc/webapi.xml:17 |
| `create_cms_page` | POST /V1/cmsPage | module-cms | etc/webapi.xml:23 |
| `update_cms_page` | PUT /V1/cmsPage/:id | module-cms | etc/webapi.xml:29 |
| `delete_cms_page` | DELETE /V1/cmsPage/:pageId | module-cms | etc/webapi.xml:35 |

**Service Class:** `Magento\Cms\Api\PageRepositoryInterface`
- `getById()` - Get page by ID
- `getList()` - Search pages
- `save()` - Create/Update page
- `deleteById()` - Delete page

---

## CMS Block Endpoints

| MCP Function | API Endpoint | Backend Module | webapi.xml Line |
|-------------|--------------|----------------|-----------------|
| `get_cms_block` | GET /V1/cmsBlock/:blockId | module-cms | etc/webapi.xml:42 |
| `search_cms_blocks` | GET /V1/cmsBlock/search | module-cms | etc/webapi.xml:48 |
| `create_cms_block` | POST /V1/cmsBlock | module-cms | etc/webapi.xml:54 |
| `update_cms_block` | PUT /V1/cmsBlock/:id | module-cms | etc/webapi.xml:60 |
| `delete_cms_block` | DELETE /V1/cmsBlock/:blockId | module-cms | etc/webapi.xml:66 |

**Service Class:** `Magento\Cms\Api\BlockRepositoryInterface`
- `getById()` - Get block by ID
- `getList()` - Search blocks
- `save()` - Create/Update block
- `deleteById()` - Delete block

---

## Product Endpoints

| MCP Function | API Endpoint | Backend Module | webapi.xml Line |
|-------------|--------------|----------------|-----------------|
| `get_products` | GET /V1/products | module-catalog | etc/webapi.xml:30 |
| `get_product` | GET /V1/products/:sku | module-catalog | etc/webapi.xml:36 |
| `create_product` | POST /V1/products | module-catalog | etc/webapi.xml:12 |
| `update_product` | PUT /V1/products/:sku | module-catalog | etc/webapi.xml:18 |
| `delete_product` | DELETE /V1/products/:sku | module-catalog | etc/webapi.xml:24 |
| `get_product_types` | GET /V1/products/types | module-catalog | etc/webapi.xml:96 |
| `get_product_attributes` | GET /V1/products/attribute-sets/:attributeSetId/attributes | module-catalog | etc/webapi.xml:132 |

**Service Classes:**
- `Magento\Catalog\Api\ProductRepositoryInterface` - Product CRUD
- `Magento\Catalog\Api\ProductTypeListInterface` - Product types
- `Magento\Catalog\Api\ProductAttributeManagementInterface` - Attributes

---

## Category Endpoints

| MCP Function | API Endpoint | Backend Module | webapi.xml Line |
|-------------|--------------|----------------|-----------------|
| `get_categories` | GET /V1/categories | module-catalog | etc/webapi.xml:345 |
| `get_category` | GET /V1/categories/:categoryId | module-catalog | etc/webapi.xml:333 |
| `search_categories` | GET /V1/categories/list | module-catalog | etc/webapi.xml:363 |
| `create_category` | POST /V1/categories | module-catalog | etc/webapi.xml:339 |
| `update_category` | PUT /V1/categories/:id | module-catalog | etc/webapi.xml:351 |
| `delete_category` | DELETE /V1/categories/:categoryId | module-catalog | etc/webapi.xml:327 |
| `get_category_products` | GET /V1/categories/:categoryId/products | module-catalog | etc/webapi.xml:447 |
| `assign_product_to_category` | POST /V1/categories/:categoryId/products | module-catalog | etc/webapi.xml:453 |

**Service Classes:**
- `Magento\Catalog\Api\CategoryRepositoryInterface` - Category CRUD
- `Magento\Catalog\Api\CategoryManagementInterface` - Category tree
- `Magento\Catalog\Api\CategoryListInterface` - Category list
- `Magento\Catalog\Api\CategoryLinkManagementInterface` - Category products

---

## Customer Endpoints

| MCP Function | API Endpoint | Backend Module | webapi.xml Line |
|-------------|--------------|----------------|-----------------|
| `get_customers` | GET /V1/customers/search | module-customer | etc/webapi.xml:167 |
| `get_customer` | GET /V1/customers/:customerId | module-customer | etc/webapi.xml:119 |
| `get_current_customer` | GET /V1/customers/me | module-customer | etc/webapi.xml:149 |
| `create_customer` | POST /V1/customers | module-customer | etc/webapi.xml:125 |
| `update_customer` | PUT /V1/customers/:customerId | module-customer | etc/webapi.xml:131 |
| `delete_customer` | DELETE /V1/customers/:customerId | module-customer | etc/webapi.xml:230 |
| `get_customer_groups` | GET /V1/customerGroups/search | module-customer | etc/webapi.xml:41 |

**Service Classes:**
- `Magento\Customer\Api\CustomerRepositoryInterface` - Customer CRUD
- `Magento\Customer\Api\AccountManagementInterface` - Account management
- `Magento\Customer\Api\GroupRepositoryInterface` - Customer groups

---

## Order Endpoints

| MCP Function | API Endpoint | Backend Module | webapi.xml Line |
|-------------|--------------|----------------|-----------------|
| `get_orders` | GET /V1/orders | module-sales | etc/webapi.xml:16 |
| `get_order` | GET /V1/orders/:id | module-sales | etc/webapi.xml:10 |
| `get_order_status` | GET /V1/orders/:id/statuses | module-sales | etc/webapi.xml:22 |
| `cancel_order` | POST /V1/orders/:id/cancel | module-sales | etc/webapi.xml:28 |
| `hold_order` | POST /V1/orders/:id/hold | module-sales | etc/webapi.xml:40 |
| `unhold_order` | POST /V1/orders/:id/unhold | module-sales | etc/webapi.xml:46 |
| `add_order_comment` | POST /V1/orders/:id/comments | module-sales | etc/webapi.xml:52 |
| `get_order_comments` | GET /V1/orders/:id/comments | module-sales | etc/webapi.xml:58 |
| `send_order_email` | POST /V1/orders/:id/emails | module-sales | etc/webapi.xml:34 |

**Service Classes:**
- `Magento\Sales\Api\OrderRepositoryInterface` - Order CRUD
- `Magento\Sales\Api\OrderManagementInterface` - Order operations

---

## Invoice Endpoints

| MCP Function | API Endpoint | Backend Module | webapi.xml Line |
|-------------|--------------|----------------|-----------------|
| `get_invoices` | GET /V1/invoices | module-sales | etc/webapi.xml:94 |
| `get_invoice` | GET /V1/invoices/:id | module-sales | etc/webapi.xml:88 |

**Service Class:** `Magento\Sales\Api\InvoiceRepositoryInterface`

---

## Cart Endpoints

| MCP Function | API Endpoint | Backend Module | webapi.xml Line |
|-------------|--------------|----------------|-----------------|
| `create_cart` | POST /V1/carts/ | module-quote | etc/webapi.xml:24 |
| `create_guest_cart` | POST /V1/guest-carts | module-quote | etc/webapi.xml:90 |
| `get_cart` | GET /V1/carts/:cartId | module-quote | etc/webapi.xml:12 |
| `get_guest_cart` | GET /V1/guest-carts/:cartId | module-quote | etc/webapi.xml:83 |
| `get_my_cart` | GET /V1/carts/mine | module-quote | etc/webapi.xml:53 |
| `add_item_to_cart` | POST /V1/carts/:cartId/items | module-quote | (cart-item routes) |
| `add_item_to_guest_cart` | POST /V1/guest-carts/:cartId/items | module-quote | (guest-cart-item routes) |
| `search_carts` | GET /V1/carts/search | module-quote | etc/webapi.xml:18 |

**Service Classes:**
- `Magento\Quote\Api\CartRepositoryInterface` - Cart repository
- `Magento\Quote\Api\CartManagementInterface` - Cart management
- `Magento\Quote\Api\GuestCartRepositoryInterface` - Guest cart
- `Magento\Quote\Api\GuestCartManagementInterface` - Guest cart management

---

## Store Endpoints

| MCP Function | API Endpoint | Backend Module | webapi.xml Line |
|-------------|--------------|----------------|-----------------|
| `get_store_configs` | GET /V1/store/storeConfigs | module-store | etc/webapi.xml |
| `get_store_groups` | GET /V1/store/storeGroups | module-store | etc/webapi.xml |
| `get_store_views` | GET /V1/store/storeViews | module-store | etc/webapi.xml |
| `get_websites` | GET /V1/store/websites | module-store | etc/webapi.xml |

**Service Classes:**
- `Magento\Store\Api\StoreConfigManagerInterface`
- `Magento\Store\Api\GroupRepositoryInterface`
- `Magento\Store\Api\StoreRepositoryInterface`
- `Magento\Store\Api\WebsiteRepositoryInterface`

---

## Summary

| Category | MCP Functions Count |
|----------|---------------------|
| Authentication | 5 |
| CMS Pages | 5 |
| CMS Blocks | 5 |
| Products | 7 |
| Categories | 8 |
| Customers | 7 |
| Orders | 9 |
| Invoices | 2 |
| Carts | 8 |
| Stores | 4 |
| **Total** | **60** |

---

## Backend File Structure

```
/var/www/magento2/vendor/magento/
├── module-cms/
│   └── etc/
│       └── webapi.xml           # CMS Page & Block API routes
├── module-catalog/
│   └── etc/
│       └── webapi.xml           # Product & Category API routes
├── module-customer/
│   └── etc/
│       └── webapi.xml           # Customer API routes
├── module-sales/
│   └── etc/
│       └── webapi.xml           # Order & Invoice API routes
├── module-quote/
│   └── etc/
│       └── webapi.xml           # Cart API routes
├── module-store/
│   └── etc/
│       └── webapi.xml           # Store API routes
└── module-integration/
    └── etc/
        └── webapi.xml           # Authentication API routes
```

---

## How to Verify

To verify any endpoint, check the webapi.xml file:

```bash
# Example: verify CMS Page endpoints
cat /mnt/data/code/images/cms/merged/var/www/magento2/vendor/magento/module-cms/etc/webapi.xml

# Example: verify Product endpoints
cat /mnt/data/code/images/cms/merged/var/www/magento2/vendor/magento/module-catalog/etc/webapi.xml

# Example: verify Customer endpoints
cat /mnt/data/code/images/cms/merged/var/www/magento2/vendor/magento/module-customer/etc/webapi.xml
```

---

## API Authentication

Magento 2 uses token-based authentication:

1. **Admin Token**: For backend/admin operations
   - Endpoint: `POST /V1/integration/admin/token`
   - Required for: CMS, Product, Category, Order, Customer management

2. **Customer Token**: For customer-specific operations
   - Endpoint: `POST /V1/integration/customer/token`
   - Required for: Customer self-service (my cart, my orders, my account)

3. **Anonymous**: Some endpoints allow anonymous access
   - Guest cart operations
   - Product/Category read operations (depending on configuration)

---

## Notes

1. **Magento 2 REST API**: All endpoints follow the pattern `/rest/V1/{resource}`

2. **Search Criteria**: List endpoints use Magento's SearchCriteria format:
   ```
   searchCriteria[filter_groups][0][filters][0][field]=name
   searchCriteria[filter_groups][0][filters][0][value]=%search%
   searchCriteria[filter_groups][0][filters][0][condition_type]=like
   ```

3. **Service Contracts**: Magento 2 uses service contracts (interfaces) defined in `Api/` directories. The `webapi.xml` maps routes to these interfaces.

4. **ACL Resources**: Each endpoint requires specific ACL permissions defined in the `<resources>` section of webapi.xml.
