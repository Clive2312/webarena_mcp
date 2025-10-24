# WebArena Shopping Website - API Documentation Index

This directory contains comprehensive documentation of all REST API endpoints available in the WebArena Magento 2 shopping website.

## Documentation Files

### 1. [README.md](README.md) - Complete API Reference
**The main documentation file** containing all 422 REST API endpoints organized by functional category.

**Contents:**
- Full list of all API endpoints
- Organized by 19 functional categories
- Each endpoint includes:
  - HTTP method and URL
  - Service class and method
  - Required permissions/resources
  - Definition file location
- Module summary with API counts
- Implementation notes and common patterns

**Use this when:** You need complete details about any API endpoint or want to browse all available APIs.

---

### 2. [API_QUICK_REFERENCE.md](API_QUICK_REFERENCE.md) - Quick Reference Guide
**A practical guide** for the most commonly used API endpoints with example requests.

**Contents:**
- Authentication (customer & admin login)
- Products (CRUD operations, search)
- Categories
- Shopping Cart (guest & customer)
- Checkout flow
- Orders
- Customer management
- Store configuration
- Common query parameters
- Error responses

**Use this when:** You need quick examples of how to use common APIs without diving into full documentation.

---

### 3. [API_IMPLEMENTATION_MAP.md](API_IMPLEMENTATION_MAP.md) - Implementation File Mapping
**Technical reference** mapping API endpoints to their PHP implementation files.

**Contents:**
- Service interface file locations
- Implementation file locations (where available)
- Grouped by module
- Shows which endpoints use each service

**Use this when:** You need to find the actual PHP code that implements an API endpoint.

---

## Quick Stats

- **Total API Endpoints**: 422
- **Total Modules**: 36
- **Base URL**: `http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/rest/V1`

### Top Categories by Endpoint Count

| Category | Endpoint Count |
|----------|----------------|
| Products & Catalog | 96 |
| Shopping Cart | 79 |
| Orders & Sales | 65 |
| Customers | 42 |
| Inventory | 27 |
| Authentication | 25 |
| Tax | 15 |
| Promotions & Coupons | 13 |
| Gift Messages | 12 |
| Checkout | 12 |

### Top Modules by Endpoint Count

| Module | Endpoint Count |
|--------|----------------|
| magento/module-catalog | 79 |
| magento/module-quote | 63 |
| magento/module-sales | 45 |
| magento/module-customer | 41 |
| magento/module-two-factor-auth | 26 |

---

## Getting Started

### 1. Authentication

Most APIs require authentication. There are two types:

**Customer Authentication:**
```bash
curl -X POST http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/rest/V1/integration/customer/token \
  -H "Content-Type: application/json" \
  -d '{"username":"customer@example.com","password":"password"}'
```

**Admin Authentication:**
```bash
curl -X POST http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/rest/V1/integration/admin/token \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"password"}'
```

### 2. Using APIs

Include the token in your requests:
```bash
curl -X GET http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/rest/V1/products/24-MB01 \
  -H "Authorization: Bearer <your-token>"
```

### 3. Common Patterns

- **List Resources**: `GET /V1/resource?searchCriteria[pageSize]=20`
- **Get Single**: `GET /V1/resource/:id`
- **Create**: `POST /V1/resource`
- **Update**: `PUT /V1/resource/:id`
- **Delete**: `DELETE /V1/resource/:id`

---

## API Categories

### Core E-commerce Operations

1. **Products & Catalog** (96 APIs)
   - Product CRUD operations
   - Product search and filtering
   - Product attributes and types
   - Product media management

2. **Shopping Cart** (79 APIs)
   - Guest cart operations
   - Customer cart operations
   - Cart item management
   - Cart totals and coupons

3. **Orders & Sales** (65 APIs)
   - Order management
   - Invoices
   - Shipments
   - Credit memos

4. **Checkout** (12 APIs)
   - Shipping information
   - Payment methods
   - Place order

### Customer Management

5. **Customers** (42 APIs)
   - Customer registration
   - Customer profile management
   - Customer groups
   - Address management

6. **Authentication** (25 APIs)
   - Token generation
   - Two-factor authentication
   - Session management

### Content & Configuration

7. **CMS** (10 APIs)
   - CMS pages
   - CMS blocks

8. **Store & Configuration** (APIs spread across multiple categories)
   - Store views
   - Websites
   - Countries
   - Currency

### Advanced Features

9. **Inventory** (27 APIs)
   - Stock status
   - Source management
   - Multi-source inventory

10. **Tax** (15 APIs)
    - Tax classes
    - Tax rates
    - Tax rules

11. **Promotions & Coupons** (13 APIs)
    - Sales rules
    - Coupon codes

12. **Reviews** (6 APIs)
    - Product reviews
    - Review management

---

## File System Structure

### API Definition Files
All API routes are defined in `webapi.xml` files located in:
```
/var/www/magento2/vendor/magento/module-*/etc/webapi.xml
/var/www/magento2/vendor/[vendor]/[package]/etc/webapi.xml
```

### Service Interfaces
Service interface definitions (PHP interfaces) are located in:
```
/var/www/magento2/vendor/magento/module-*/Api/
```

### Service Implementations
Service implementations (PHP classes) are typically in:
```
/var/www/magento2/vendor/magento/module-*/Model/
```

---

## Additional Resources

### Raw Data Files
- `api_definitions.json` - Complete API data in JSON format
- `implementation_map.json` - Service class to file mapping in JSON

### Generation Scripts
- `parse_apis.py` - Python script to extract APIs from webapi.xml files
- `generate_readme.py` - Generates the main README.md
- `create_implementation_map.py` - Maps APIs to implementation files

---

## Magento 2 REST API Architecture

### How APIs Work

1. **Route Definition** (`webapi.xml`)
   - Defines the URL route, HTTP method
   - Maps to a service interface and method
   - Specifies required ACL resources

2. **Service Interface** (`Api/XxxInterface.php`)
   - PHP interface defining the contract
   - Method signatures with typed parameters
   - Return type definitions

3. **Service Implementation** (`Model/Xxx.php`)
   - Concrete class implementing the interface
   - Business logic implementation
   - Data persistence and retrieval

4. **Dependency Injection** (`di.xml`)
   - Maps interfaces to implementations
   - Defines constructor dependencies
   - Plugin configurations

### ACL Resources

APIs are protected by ACL (Access Control List) resources:
- **`self`**: Customer can only access their own data
- **`anonymous`**: No authentication required
- **`Magento_Catalog::products`**: Requires catalog permissions
- **`Magento_Sales::actions_view`**: Requires sales view permissions

---

## Example Workflow: Creating an Order

1. **Authenticate** - Get customer token
   - `POST /V1/integration/customer/token`

2. **Create Cart** - Initialize shopping cart
   - `POST /V1/carts/mine`

3. **Add Products** - Add items to cart
   - `POST /V1/carts/mine/items`

4. **Set Shipping** - Set shipping address and method
   - `POST /V1/carts/mine/shipping-information`

5. **Set Payment** - Set billing address and payment
   - `POST /V1/carts/mine/payment-information`

6. **Place Order** - Finalize the order
   - Returns order ID

---

## Notes

- All endpoints are under the `/V1/` namespace (API version 1)
- Most endpoints support standard HTTP methods (GET, POST, PUT, DELETE)
- Query parameters use Magento's `searchCriteria` format
- Response format is JSON
- Timestamps are in UTC
- Pagination is supported via `searchCriteria` parameters

---

*Documentation generated from the extracted WebArena Magento 2 Docker filesystem*
*Last updated: 2025-10-24*
