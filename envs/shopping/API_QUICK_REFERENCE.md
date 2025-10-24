# WebArena Magento 2 API - Quick Reference

This is a quick reference guide for the most commonly used REST API endpoints in the WebArena shopping website.

**Base URL**: `http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/rest/V1`

## Authentication

### Customer Login
```
POST /integration/customer/token
Body: {"username": "customer@example.com", "password": "password"}
Response: "customer-token-string"
```

### Admin Login
```
POST /integration/admin/token
Body: {"username": "admin", "password": "password"}
Response: "admin-token-string"
```

### Using Tokens
Add token to request headers:
```
Authorization: Bearer <token>
```

---

## Products

### List Products
```
GET /products?searchCriteria[pageSize]=20&searchCriteria[currentPage]=1
```

### Get Product by SKU
```
GET /products/:sku
Example: GET /products/24-MB01
```

### Search Products
```
GET /products?searchCriteria[filter_groups][0][filters][0][field]=name&searchCriteria[filter_groups][0][filters][0][value]=%shirt%&searchCriteria[filter_groups][0][filters][0][condition_type]=like
```

### Create Product (Admin)
```
POST /products
Body: {
  "product": {
    "sku": "my-product",
    "name": "My Product",
    "price": 19.99,
    ...
  }
}
```

### Update Product (Admin)
```
PUT /products/:sku
```

### Delete Product (Admin)
```
DELETE /products/:sku
```

---

## Categories

### List Categories
```
GET /categories
```

### Get Category
```
GET /categories/:categoryId
```

### Get Category Products
```
GET /categories/:categoryId/products
```

---

## Shopping Cart (Guest)

### Create Guest Cart
```
POST /guest-carts
Response: "cart-id-string"
```

### Get Guest Cart
```
GET /guest-carts/:cartId
```

### Add Item to Guest Cart
```
POST /guest-carts/:cartId/items
Body: {
  "cartItem": {
    "sku": "24-MB01",
    "qty": 1,
    "quote_id": "cart-id"
  }
}
```

---

## Shopping Cart (Customer)

### Create Customer Cart
```
POST /carts/mine
Header: Authorization: Bearer <customer-token>
Response: cart-id
```

### Get Customer Cart
```
GET /carts/mine
Header: Authorization: Bearer <customer-token>
```

### Add Item to Cart
```
POST /carts/mine/items
Header: Authorization: Bearer <customer-token>
Body: {
  "cartItem": {
    "sku": "24-MB01",
    "qty": 1
  }
}
```

### Update Cart Item
```
PUT /carts/mine/items/:itemId
Body: {
  "cartItem": {
    "qty": 2
  }
}
```

### Remove Cart Item
```
DELETE /carts/mine/items/:itemId
```

### Get Cart Totals
```
GET /carts/mine/totals
```

### Apply Coupon
```
PUT /carts/mine/coupons/:couponCode
```

### Remove Coupon
```
DELETE /carts/mine/coupons
```

---

## Checkout

### Set Shipping Address
```
POST /carts/mine/shipping-information
Body: {
  "addressInformation": {
    "shipping_address": {
      "firstname": "John",
      "lastname": "Doe",
      "street": ["123 Main St"],
      "city": "New York",
      "region": "NY",
      "postcode": "10001",
      "country_id": "US",
      "telephone": "555-1234"
    },
    "shipping_carrier_code": "flatrate",
    "shipping_method_code": "flatrate"
  }
}
```

### Get Shipping Methods
```
POST /carts/mine/estimate-shipping-methods
Body: {
  "address": {
    "country_id": "US",
    "postcode": "10001"
  }
}
```

### Get Payment Methods
```
GET /carts/mine/payment-methods
```

### Place Order
```
POST /carts/mine/payment-information
Body: {
  "paymentMethod": {
    "method": "checkmo"
  },
  "billing_address": {
    "firstname": "John",
    "lastname": "Doe",
    "street": ["123 Main St"],
    "city": "New York",
    "region": "NY",
    "postcode": "10001",
    "country_id": "US",
    "telephone": "555-1234"
  }
}
Response: order-id
```

---

## Orders

### List Customer Orders
```
GET /orders?searchCriteria[pageSize]=20
Header: Authorization: Bearer <customer-token>
```

### Get Order
```
GET /orders/:orderId
Header: Authorization: Bearer <customer-token>
```

### Cancel Order (Admin)
```
POST /orders/:orderId/cancel
Header: Authorization: Bearer <admin-token>
```

---

## Customers

### Register Customer
```
POST /customers
Body: {
  "customer": {
    "email": "customer@example.com",
    "firstname": "John",
    "lastname": "Doe",
    "websiteId": 1,
    "storeId": 1
  },
  "password": "SecurePassword123"
}
```

### Get Current Customer
```
GET /customers/me
Header: Authorization: Bearer <customer-token>
```

### Update Customer
```
PUT /customers/me
Header: Authorization: Bearer <customer-token>
Body: {
  "customer": {
    "firstname": "Jane",
    ...
  }
}
```

### Check Email Availability
```
POST /customers/isEmailAvailable
Body: {
  "customerEmail": "test@example.com",
  "websiteId": 1
}
```

---

## Store Configuration

### Get Store Config
```
GET /store/storeConfigs
```

### Get Websites
```
GET /store/websites
```

### Get Store Views
```
GET /store/storeViews
```

### Get Countries
```
GET /directory/countries
```

### Get Currency
```
GET /directory/currency
```

---

## Inventory

### Get Stock Status
```
GET /stockStatuses/:sku
```

### Check Product Salable
```
GET /inventory/stock-status/:sku
```

---

## Search

### Search Products
```
GET /search?searchCriteria[requestName]=quick_search_container&searchCriteria[filter_groups][0][filters][0][field]=search_term&searchCriteria[filter_groups][0][filters][0][value]=shirt
```

---

## Reviews

### Get Product Reviews
```
GET /products/:sku/reviews
```

### Get Review
```
GET /reviews/:reviewId
```

### Create Review
```
POST /reviews
Body: {
  "review": {
    "nickname": "John",
    "title": "Great product",
    "detail": "I love this product!",
    "ratings": [
      {
        "rating_name": "Quality",
        "value": 5
      }
    ]
  }
}
```

---

## Tax

### Get Tax Classes
```
GET /taxClasses/search
```

### Get Tax Rates
```
GET /taxRates/search
```

---

## CMS

### Get CMS Pages
```
GET /cmsPage/search
```

### Get CMS Page
```
GET /cmsPage/:pageId
```

### Get CMS Blocks
```
GET /cmsBlock/search
```

---

## Common Query Parameters

### Pagination
```
searchCriteria[pageSize]=20
searchCriteria[currentPage]=1
```

### Filtering
```
searchCriteria[filter_groups][0][filters][0][field]=name
searchCriteria[filter_groups][0][filters][0][value]=value
searchCriteria[filter_groups][0][filters][0][condition_type]=eq
```

**Condition Types**: `eq`, `neq`, `like`, `gt`, `lt`, `gteq`, `lteq`, `in`, `nin`

### Sorting
```
searchCriteria[sortOrders][0][field]=name
searchCriteria[sortOrders][0][direction]=ASC
```

---

## Error Responses

### 401 Unauthorized
```json
{
  "message": "The consumer isn't authorized to access %resources.",
  "parameters": {
    "resources": "Magento_Catalog::products"
  }
}
```

### 404 Not Found
```json
{
  "message": "The product that was requested doesn't exist."
}
```

### 400 Bad Request
```json
{
  "message": "Invalid request data"
}
```

---

## Implementation Files

For detailed implementation information, see:
- **Full API Documentation**: [README.md](README.md)
- **Service Definitions**: `/var/www/magento2/vendor/magento/module-*/Api/`
- **API Route Definitions**: `/var/www/magento2/vendor/magento/module-*/etc/webapi.xml`

---

*This quick reference covers the most commonly used endpoints. For a complete list of all 422 API endpoints, see the full [README.md](README.md) documentation.*
