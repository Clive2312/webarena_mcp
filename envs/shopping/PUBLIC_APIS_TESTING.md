# Testing WebArena APIs - Public vs Protected Endpoints

## Why You Got an Authorization Error

When you visited `http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/rest/V1/products` in your browser, you got this error:

```xml
<response>
  <message>The consumer isn't authorized to access %resources.</message>
  <parameters>
    <resources>Magento_Catalog::products</resources>
  </parameters>
</response>
```

**This is expected!** The `/V1/products` endpoint requires authentication (either customer or admin token). Most Magento 2 API endpoints require authentication for security.

---

## Publicly Accessible Endpoints (No Auth Required)

Out of **422 total endpoints**, only **61 endpoints** allow anonymous access. Here are the most useful ones you can test directly in your browser:

### 1. Store & Directory APIs

#### ✅ Get Countries List
```
http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/rest/V1/directory/countries
```
Returns a list of all countries with their regions.

#### ✅ Get Specific Country
```
http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/rest/V1/directory/countries/US
```
Returns details for a specific country (replace `US` with any country code).

#### ✅ Get Currency Information
```
http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/rest/V1/directory/currency
```
Returns available currencies.

### 2. Guest Cart APIs

These work without authentication for guest users:

#### Create Guest Cart (POST only)
```bash
curl -X POST http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/rest/V1/guest-carts
```
Returns a cart ID string.

#### Get Guest Cart
```
http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/rest/V1/guest-carts/{cartId}
```
Replace `{cartId}` with the cart ID from the POST request.

### 3. Search API

#### ✅ Search Products
```
http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/rest/V1/search?searchCriteria[requestName]=quick_search_container&searchCriteria[filter_groups][0][filters][0][field]=search_term&searchCriteria[filter_groups][0][filters][0][value]=shirt
```

### 4. Authentication Endpoints (These ARE Public)

#### ✅ Admin Login (POST)
```bash
curl -X POST http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/rest/V1/integration/admin/token \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}'
```

#### ✅ Customer Login (POST - returns token but endpoint itself is public)
```bash
curl -X POST http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/rest/V1/integration/customer/token \
  -H "Content-Type: application/json" \
  -d '{"username":"customer@example.com","password":"password123"}'
```

### 5. Product Render Info

```
http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/rest/V1/products-render-info
```

---

## Testing Protected Endpoints

Most endpoints (like `/V1/products`) require authentication. Here's how to test them:

### Step 1: Get an Authentication Token

You need to authenticate first to get a token. There are two types:

#### Option A: Customer Token (for customer operations)

**Using curl:**
```bash
curl -X POST \
  http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/rest/V1/integration/customer/token \
  -H "Content-Type: application/json" \
  -d '{"username":"roni_cost@example.com","password":"roni_cost3@example.com"}'
```

**Response:**
```
"abc123def456token789"
```

#### Option B: Admin Token (for admin operations)

```bash
curl -X POST \
  http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/rest/V1/integration/admin/token \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}'
```

### Step 2: Use the Token in API Requests

**Using curl with token:**
```bash
TOKEN="your-token-here"

curl -X GET \
  http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/rest/V1/products?searchCriteria[pageSize]=5 \
  -H "Authorization: Bearer $TOKEN"
```

**Using a browser extension:**
1. Install a browser extension like "ModHeader" (Chrome) or "Header Editor" (Firefox)
2. Add a custom header:
   - **Name**: `Authorization`
   - **Value**: `Bearer your-token-here`
3. Now you can visit protected endpoints in your browser

### Step 3: Examples with Authentication

#### Get Products (requires auth)
```bash
curl -X GET \
  "http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/rest/V1/products?searchCriteria[pageSize]=3" \
  -H "Authorization: Bearer $TOKEN"
```

#### Get Specific Product by SKU
```bash
curl -X GET \
  "http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/rest/V1/products/24-MB01" \
  -H "Authorization: Bearer $TOKEN"
```

#### Get Customer's Cart
```bash
curl -X GET \
  "http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/rest/V1/carts/mine" \
  -H "Authorization: Bearer $CUSTOMER_TOKEN"
```

---

## Complete List of Public (Anonymous) Endpoints

Here are all 61 endpoints that **don't require authentication**:

### Authentication (6 endpoints)
- `POST /V1/integration/admin/token` - Get admin token
- `POST /V1/integration/customer/token` - Get customer token (endpoint is public, but returns a token)

### Two-Factor Auth (18 endpoints)
- Various 2FA setup and verification endpoints
- All start with `/V1/tfa/...`

### Directory & Store (3 endpoints)
- `GET /V1/directory/currency`
- `GET /V1/directory/countries`
- `GET /V1/directory/countries/:countryId`

### Guest Cart Operations (29 endpoints)
- `POST /V1/guest-carts` - Create guest cart
- `GET /V1/guest-carts/:cartId` - Get guest cart
- `POST /V1/guest-carts/:cartId/items` - Add items
- `PUT /V1/guest-carts/:cartId/items/:itemId` - Update item
- `DELETE /V1/guest-carts/:cartId/items/:itemId` - Remove item
- And more cart operations...

### Checkout & Payment (11 endpoints)
- Guest checkout operations
- `/V1/guest-carts/:cartId/payment-information`
- `/V1/guest-carts/:cartId/shipping-information`
- Checkout agreements

### Search (1 endpoint)
- `GET /V1/search`

### Other (3 endpoints)
- `GET /V1/products-render-info`
- `GET /V1/applepay/auth`
- `GET /V1/inventory/in-store-pickup/pickup-locations/`

---

## Testing Tools

### 1. Browser
Good for: GET requests to public endpoints
- Just paste the URL in the address bar
- Works for: countries, currency, search (with complex query params)

### 2. curl (Command Line)
Good for: All request types, adding headers, POST data
```bash
curl -X GET "http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/rest/V1/directory/countries"
```

### 3. Postman / Insomnia
Good for: Interactive API testing with auth
- Create a collection
- Set up environment variables for tokens
- Save and reuse requests

### 4. Python (requests library)
Good for: Automation and testing
```python
import requests

# Get token
response = requests.post(
    'http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/rest/V1/integration/customer/token',
    json={'username': 'customer@example.com', 'password': 'password'}
)
token = response.json()

# Use token
headers = {'Authorization': f'Bearer {token}'}
products = requests.get(
    'http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/rest/V1/products',
    headers=headers,
    params={'searchCriteria[pageSize]': 5}
)
```

---

## Common Error Messages

### 401 Unauthorized
```xml
<message>The consumer isn't authorized to access %resources.</message>
```
**Solution**: You need to authenticate and provide a token.

### 404 Not Found
```json
{"message": "The product that was requested doesn't exist."}
```
**Solution**: Check the URL and resource ID.

### 400 Bad Request
```json
{"message": "Invalid request data"}
```
**Solution**: Check your request body format and required fields.

---

## Quick Test Checklist

Try these in order to verify the API is working:

1. ✅ **Test Public Endpoint** (no auth needed):
   ```
   http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/rest/V1/directory/countries
   ```

2. ✅ **Get Admin Token** (using curl or Postman):
   ```bash
   curl -X POST http://...8082/rest/V1/integration/admin/token \
     -H "Content-Type: application/json" \
     -d '{"username":"admin","password":"admin123"}'
   ```

3. ✅ **Test Protected Endpoint** (using token):
   ```bash
   curl -H "Authorization: Bearer <token>" \
     http://...8082/rest/V1/products?searchCriteria[pageSize]=2
   ```

---

## Summary

- **Total APIs**: 422
- **Public (Anonymous)**: 61 endpoints
- **Protected (Auth Required)**: 361 endpoints

**To test in browser without auth:**
- Use: `/V1/directory/countries`, `/V1/directory/currency`, `/V1/search`

**To test protected endpoints:**
1. Get a token via `/V1/integration/customer/token` or `/V1/integration/admin/token`
2. Add header: `Authorization: Bearer <token>`
3. Make your API request

---

*See [API_QUICK_REFERENCE.md](API_QUICK_REFERENCE.md) for more detailed examples of using authenticated endpoints.*
