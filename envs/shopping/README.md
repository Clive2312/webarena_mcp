# WebArena Magento 2 REST API Documentation

This document catalogs all REST API endpoints defined in the WebArena shopping website.

**Base URL**: `http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/rest/`

**Total APIs**: 422
**Total Modules**: 36

---

## Table of Contents

1. [Authentication](#authentication)
2. [Bulk Operations](#bulk-operations)
3. [Bundle Products](#bundle-products)
4. [CMS](#cms)
5. [Checkout](#checkout)
6. [Configurable Products](#configurable-products)
7. [Customers](#customers)
8. [EAV Attributes](#eav-attributes)
9. [Gift Messages](#gift-messages)
10. [Integration](#integration)
11. [Inventory](#inventory)
12. [Orders & Sales](#orders--sales)
13. [Other](#other)
14. [Products & Catalog](#products--catalog)
15. [Reviews](#reviews)
16. [Search](#search)
17. [Shopping Cart](#shopping-cart)
18. [Store & Configuration](#store--configuration)
19. [Tax](#tax)

---

## Authentication

**Total Endpoints**: 25

### Module: `magento/module-two-factor-auth`

#### `GET /V1/tfa/installed-providers`

- **Service Class**: `Magento\TwoFactorAuth\Api\TfaInterface`
- **Service Method**: `getAllProviders`
- **Required Resources**: `Magento_TwoFactorAuth::tfa`
- **Definition File**: `vendor/magento/module-two-factor-auth/etc/webapi.xml`

#### `GET /V1/tfa/forced-providers`

- **Service Class**: `Magento\TwoFactorAuth\Api\TfaInterface`
- **Service Method**: `getForcedProviders`
- **Required Resources**: `Magento_TwoFactorAuth::tfa`
- **Definition File**: `vendor/magento/module-two-factor-auth/etc/webapi.xml`

#### `GET /V1/tfa/user-providers/:userId`

- **Service Class**: `Magento\TwoFactorAuth\Api\TfaInterface`
- **Service Method**: `getUserProviders`
- **Required Resources**: `Magento_TwoFactorAuth::tfa`
- **Definition File**: `vendor/magento/module-two-factor-auth/etc/webapi.xml`

#### `GET /V1/tfa/providers-to-activate/:userId`

- **Service Class**: `Magento\TwoFactorAuth\Api\TfaInterface`
- **Service Method**: `getProvidersToActivate`
- **Required Resources**: `Magento_TwoFactorAuth::tfa`
- **Definition File**: `vendor/magento/module-two-factor-auth/etc/webapi.xml`

#### `GET /V1/tfa/default-provider-code/:userId`

- **Service Class**: `Magento\TwoFactorAuth\Api\UserConfigManagerInterface`
- **Service Method**: `getDefaultProvider`
- **Required Resources**: `Magento_TwoFactorAuth::tfa`
- **Definition File**: `vendor/magento/module-two-factor-auth/etc/webapi.xml`

#### `PUT /V1/tfa/default-provider-code/:userId`

- **Service Class**: `Magento\TwoFactorAuth\Api\TfaInterface`
- **Service Method**: `setDefaultProviderCode`
- **Required Resources**: `Magento_TwoFactorAuth::tfa`
- **Definition File**: `vendor/magento/module-two-factor-auth/etc/webapi.xml`

#### `PUT /V1/tfa/user-providers/:userId`

- **Service Class**: `Magento\TwoFactorAuth\Api\TfaInterface`
- **Service Method**: `setProvidersCodes`
- **Required Resources**: `Magento_TwoFactorAuth::tfa`
- **Definition File**: `vendor/magento/module-two-factor-auth/etc/webapi.xml`

#### `GET /V1/tfa/tfat-user-providers`

- **Service Class**: `Magento\TwoFactorAuth\Api\TfatActionsInterface`
- **Service Method**: `getUserProviders`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-two-factor-auth/etc/webapi.xml`

#### `GET /V1/tfa/tfat-providers-to-activate`

- **Service Class**: `Magento\TwoFactorAuth\Api\TfatActionsInterface`
- **Service Method**: `getProvidersToActivate`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-two-factor-auth/etc/webapi.xml`

#### `POST /V1/tfa/provider/google/configure`

- **Service Class**: `Magento\TwoFactorAuth\Api\GoogleConfigureInterface`
- **Service Method**: `getConfigurationData`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-two-factor-auth/etc/webapi.xml`

#### `POST /V1/tfa/provider/google/authenticate`

- **Service Class**: `Magento\TwoFactorAuth\Api\GoogleAuthenticateInterface`
- **Service Method**: `createAdminAccessToken`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-two-factor-auth/etc/webapi.xml`

#### `POST /V1/tfa/provider/google/activate`

- **Service Class**: `Magento\TwoFactorAuth\Api\GoogleConfigureInterface`
- **Service Method**: `activate`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-two-factor-auth/etc/webapi.xml`

#### `POST /V1/tfa/provider/authy/configure`

- **Service Class**: `Magento\TwoFactorAuth\Api\AuthyConfigureInterface`
- **Service Method**: `sendDeviceRegistrationPrompt`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-two-factor-auth/etc/webapi.xml`

#### `POST /V1/tfa/provider/authy/activate`

- **Service Class**: `Magento\TwoFactorAuth\Api\AuthyConfigureInterface`
- **Service Method**: `activate`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-two-factor-auth/etc/webapi.xml`

#### `POST /V1/tfa/provider/authy/authenticate`

- **Service Class**: `Magento\TwoFactorAuth\Api\AuthyAuthenticateInterface`
- **Service Method**: `createAdminAccessTokenWithCredentials`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-two-factor-auth/etc/webapi.xml`

#### `POST /V1/tfa/provider/authy/send-token/:via`

- **Service Class**: `Magento\TwoFactorAuth\Api\AuthyAuthenticateInterface`
- **Service Method**: `sendToken`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-two-factor-auth/etc/webapi.xml`

#### `POST /V1/tfa/provider/authy/authenticate-onetouch`

- **Service Class**: `Magento\TwoFactorAuth\Api\AuthyAuthenticateInterface`
- **Service Method**: `creatAdminAccessTokenWithOneTouch`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-two-factor-auth/etc/webapi.xml`

#### `POST /V1/tfa/provider/u2fkey/configure`

- **Service Class**: `Magento\TwoFactorAuth\Api\U2fKeyConfigureInterface`
- **Service Method**: `getRegistrationData`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-two-factor-auth/etc/webapi.xml`

#### `POST /V1/tfa/provider/u2fkey/activate`

- **Service Class**: `Magento\TwoFactorAuth\Api\U2fKeyConfigureInterface`
- **Service Method**: `activate`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-two-factor-auth/etc/webapi.xml`

#### `POST /V1/tfa/provider/u2fkey/authentication-challenge`

- **Service Class**: `Magento\TwoFactorAuth\Api\U2fKeyAuthenticateInterface`
- **Service Method**: `getAuthenticationData`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-two-factor-auth/etc/webapi.xml`

#### `POST /V1/tfa/provider/u2fkey/verify`

- **Service Class**: `Magento\TwoFactorAuth\Api\U2fKeyAuthenticateInterface`
- **Service Method**: `createAdminAccessToken`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-two-factor-auth/etc/webapi.xml`

#### `POST /V1/tfa/provider/duo_security/configure`

- **Service Class**: `Magento\TwoFactorAuth\Api\DuoConfigureInterface`
- **Service Method**: `getConfigurationData`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-two-factor-auth/etc/webapi.xml`

#### `POST /V1/tfa/provider/duo_security/activate`

- **Service Class**: `Magento\TwoFactorAuth\Api\DuoConfigureInterface`
- **Service Method**: `activate`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-two-factor-auth/etc/webapi.xml`

#### `POST /V1/tfa/provider/duo_security/get-authentication-data`

- **Service Class**: `Magento\TwoFactorAuth\Api\DuoAuthenticateInterface`
- **Service Method**: `getAuthenticateData`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-two-factor-auth/etc/webapi.xml`

#### `POST /V1/tfa/provider/duo_security/authenticate`

- **Service Class**: `Magento\TwoFactorAuth\Api\DuoAuthenticateInterface`
- **Service Method**: `createAdminAccessTokenWithCredentials`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-two-factor-auth/etc/webapi.xml`

---

## Bulk Operations

**Total Endpoints**: 4

### Module: `magento/module-asynchronous-operations`

#### `GET /V1/bulk/:bulkUuid/detailed-status`

- **Service Class**: `Magento\AsynchronousOperations\Api\BulkStatusInterface`
- **Service Method**: `getBulkDetailedStatus`
- **Required Resources**: `Magento_Logging::system_magento_logging_bulk_operations`
- **Definition File**: `vendor/magento/module-asynchronous-operations/etc/webapi.xml`

#### `GET /V1/bulk/:bulkUuid/status`

- **Service Class**: `Magento\AsynchronousOperations\Api\BulkStatusInterface`
- **Service Method**: `getBulkShortStatus`
- **Required Resources**: `Magento_Logging::system_magento_logging_bulk_operations`
- **Definition File**: `vendor/magento/module-asynchronous-operations/etc/webapi.xml`

#### `GET /V1/bulk/:bulkUuid/operation-status/:status`

- **Service Class**: `Magento\AsynchronousOperations\Api\BulkStatusInterface`
- **Service Method**: `getOperationsCountByBulkIdAndStatus`
- **Required Resources**: `Magento_Logging::system_magento_logging_bulk_operations`
- **Definition File**: `vendor/magento/module-asynchronous-operations/etc/webapi.xml`

#### `GET /V1/bulk`

- **Service Class**: `Magento\AsynchronousOperations\Api\OperationRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Logging::system_magento_logging_bulk_operations`
- **Definition File**: `vendor/magento/module-asynchronous-operations/etc/webapi.xml`

---

## Bundle Products

**Total Endpoints**: 10

### Module: `magento/module-bundle`

#### `POST /V1/bundle-products/:sku/links/:optionId`

- **Service Class**: `Magento\Bundle\Api\ProductLinkManagementInterface`
- **Service Method**: `addChildByProductSku`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-bundle/etc/webapi.xml`

#### `PUT /V1/bundle-products/:sku/links/:id`

- **Service Class**: `Magento\Bundle\Api\ProductLinkManagementInterface`
- **Service Method**: `saveChild`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-bundle/etc/webapi.xml`

#### `GET /V1/bundle-products/:productSku/children`

- **Service Class**: `Magento\Bundle\Api\ProductLinkManagementInterface`
- **Service Method**: `getChildren`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-bundle/etc/webapi.xml`

#### `DELETE /V1/bundle-products/:sku/options/:optionId/children/:childSku`

- **Service Class**: `Magento\Bundle\Api\ProductLinkManagementInterface`
- **Service Method**: `removeChild`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-bundle/etc/webapi.xml`

#### `GET /V1/bundle-products/:sku/options/all`

- **Service Class**: `Magento\Bundle\Api\ProductOptionRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-bundle/etc/webapi.xml`

#### `GET /V1/bundle-products/options/types`

- **Service Class**: `Magento\Bundle\Api\ProductOptionTypeListInterface`
- **Service Method**: `getItems`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-bundle/etc/webapi.xml`

#### `GET /V1/bundle-products/:sku/options/:optionId`

- **Service Class**: `Magento\Bundle\Api\ProductOptionRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-bundle/etc/webapi.xml`

#### `POST /V1/bundle-products/options/add`

- **Service Class**: `Magento\Bundle\Api\ProductOptionManagementInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-bundle/etc/webapi.xml`

#### `PUT /V1/bundle-products/options/:optionId`

- **Service Class**: `Magento\Bundle\Api\ProductOptionManagementInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-bundle/etc/webapi.xml`

#### `DELETE /V1/bundle-products/:sku/options/:optionId`

- **Service Class**: `Magento\Bundle\Api\ProductOptionRepositoryInterface`
- **Service Method**: `deleteById`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-bundle/etc/webapi.xml`

---

## CMS

**Total Endpoints**: 10

### Module: `magento/module-cms`

#### `GET /V1/cmsPage/:pageId`

- **Service Class**: `Magento\Cms\Api\PageRepositoryInterface`
- **Service Method**: `getById`
- **Required Resources**: `Magento_Cms::page`
- **Definition File**: `vendor/magento/module-cms/etc/webapi.xml`

#### `GET /V1/cmsPage/search`

- **Service Class**: `Magento\Cms\Api\PageRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Cms::page`
- **Definition File**: `vendor/magento/module-cms/etc/webapi.xml`

#### `POST /V1/cmsPage`

- **Service Class**: `Magento\Cms\Api\PageRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Cms::save`
- **Definition File**: `vendor/magento/module-cms/etc/webapi.xml`

#### `PUT /V1/cmsPage/:id`

- **Service Class**: `Magento\Cms\Api\PageRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Cms::save`
- **Definition File**: `vendor/magento/module-cms/etc/webapi.xml`

#### `DELETE /V1/cmsPage/:pageId`

- **Service Class**: `Magento\Cms\Api\PageRepositoryInterface`
- **Service Method**: `deleteById`
- **Required Resources**: `Magento_Cms::page_delete`
- **Definition File**: `vendor/magento/module-cms/etc/webapi.xml`

#### `GET /V1/cmsBlock/:blockId`

- **Service Class**: `Magento\Cms\Api\BlockRepositoryInterface`
- **Service Method**: `getById`
- **Required Resources**: `Magento_Cms::block`
- **Definition File**: `vendor/magento/module-cms/etc/webapi.xml`

#### `GET /V1/cmsBlock/search`

- **Service Class**: `Magento\Cms\Api\BlockRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Cms::block`
- **Definition File**: `vendor/magento/module-cms/etc/webapi.xml`

#### `POST /V1/cmsBlock`

- **Service Class**: `Magento\Cms\Api\BlockRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Cms::block`
- **Definition File**: `vendor/magento/module-cms/etc/webapi.xml`

#### `PUT /V1/cmsBlock/:id`

- **Service Class**: `Magento\Cms\Api\BlockRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Cms::block`
- **Definition File**: `vendor/magento/module-cms/etc/webapi.xml`

#### `DELETE /V1/cmsBlock/:blockId`

- **Service Class**: `Magento\Cms\Api\BlockRepositoryInterface`
- **Service Method**: `deleteById`
- **Required Resources**: `Magento_Cms::block`
- **Definition File**: `vendor/magento/module-cms/etc/webapi.xml`

---

## Checkout

**Total Endpoints**: 5

### Module: `magento/module-checkout`

#### `POST /V1/guest-carts/:cartId/shipping-information`

- **Service Class**: `Magento\Checkout\Api\GuestShippingInformationManagementInterface`
- **Service Method**: `saveAddressInformation`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-checkout/etc/webapi.xml`

#### `POST /V1/guest-carts/:cartId/totals-information`

- **Service Class**: `Magento\Checkout\Api\GuestTotalsInformationManagementInterface`
- **Service Method**: `calculate`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-checkout/etc/webapi.xml`

#### `POST /V1/guest-carts/:cartId/payment-information`

- **Service Class**: `Magento\Checkout\Api\GuestPaymentInformationManagementInterface`
- **Service Method**: `savePaymentInformationAndPlaceOrder`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-checkout/etc/webapi.xml`

#### `GET /V1/guest-carts/:cartId/payment-information`

- **Service Class**: `Magento\Checkout\Api\GuestPaymentInformationManagementInterface`
- **Service Method**: `getPaymentInformation`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-checkout/etc/webapi.xml`

#### `POST /V1/guest-carts/:cartId/set-payment-information`

- **Service Class**: `Magento\Checkout\Api\GuestPaymentInformationManagementInterface`
- **Service Method**: `savePaymentInformation`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-checkout/etc/webapi.xml`

---

## Configurable Products

**Total Endpoints**: 9

### Module: `magento/module-configurable-product`

#### `GET /V1/configurable-products/:sku/children`

- **Service Class**: `Magento\ConfigurableProduct\Api\LinkManagementInterface`
- **Service Method**: `getChildren`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-configurable-product/etc/webapi.xml`

#### `DELETE /V1/configurable-products/:sku/children/:childSku`

- **Service Class**: `Magento\ConfigurableProduct\Api\LinkManagementInterface`
- **Service Method**: `removeChild`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-configurable-product/etc/webapi.xml`

#### `PUT /V1/configurable-products/variation`

- **Service Class**: `Magento\ConfigurableProduct\Api\ConfigurableProductManagementInterface`
- **Service Method**: `generateVariation`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-configurable-product/etc/webapi.xml`

#### `POST /V1/configurable-products/:sku/child`

- **Service Class**: `Magento\ConfigurableProduct\Api\LinkManagementInterface`
- **Service Method**: `addChild`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-configurable-product/etc/webapi.xml`

#### `GET /V1/configurable-products/:sku/options/:id`

- **Service Class**: `Magento\ConfigurableProduct\Api\OptionRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-configurable-product/etc/webapi.xml`

#### `GET /V1/configurable-products/:sku/options/all`

- **Service Class**: `Magento\ConfigurableProduct\Api\OptionRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-configurable-product/etc/webapi.xml`

#### `POST /V1/configurable-products/:sku/options`

- **Service Class**: `Magento\ConfigurableProduct\Api\OptionRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-configurable-product/etc/webapi.xml`

#### `PUT /V1/configurable-products/:sku/options/:id`

- **Service Class**: `Magento\ConfigurableProduct\Api\OptionRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-configurable-product/etc/webapi.xml`

#### `DELETE /V1/configurable-products/:sku/options/:id`

- **Service Class**: `Magento\ConfigurableProduct\Api\OptionRepositoryInterface`
- **Service Method**: `deleteById`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-configurable-product/etc/webapi.xml`

---

## Customers

**Total Endpoints**: 42

### Module: `magento/module-customer`

#### `GET /V1/customerGroups/:id`

- **Service Class**: `Magento\Customer\Api\GroupRepositoryInterface`
- **Service Method**: `getById`
- **Required Resources**: `Magento_Customer::group`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `GET /V1/customerGroups/default/:storeId`

- **Service Class**: `Magento\Customer\Api\GroupManagementInterface`
- **Service Method**: `getDefaultGroup`
- **Required Resources**: `Magento_Customer::group`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `GET /V1/customerGroups/default`

- **Service Class**: `Magento\Customer\Api\GroupManagementInterface`
- **Service Method**: `getDefaultGroup`
- **Required Resources**: `Magento_Customer::group`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `PUT /V1/customerGroups/default/:id`

- **Service Class**: `Magento\Customer\Api\CustomerGroupConfigInterface`
- **Service Method**: `setDefaultCustomerGroup`
- **Required Resources**: `Magento_Customer::group`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `GET /V1/customerGroups/:id/permissions`

- **Service Class**: `Magento\Customer\Api\GroupManagementInterface`
- **Service Method**: `isReadonly`
- **Required Resources**: `Magento_Customer::group`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `GET /V1/customerGroups/search`

- **Service Class**: `Magento\Customer\Api\GroupRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Customer::group`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `POST /V1/customerGroups`

- **Service Class**: `Magento\Customer\Api\GroupRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Customer::group`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `PUT /V1/customerGroups/:id`

- **Service Class**: `Magento\Customer\Api\GroupRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Customer::group`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `DELETE /V1/customerGroups/:id`

- **Service Class**: `Magento\Customer\Api\GroupRepositoryInterface`
- **Service Method**: `deleteById`
- **Required Resources**: `Magento_Customer::group`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `GET /V1/attributeMetadata/customer/attribute/:attributeCode`

- **Service Class**: `Magento\Customer\Api\CustomerMetadataInterface`
- **Service Method**: `getAttributeMetadata`
- **Required Resources**: `Magento_Customer::customer`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `GET /V1/attributeMetadata/customer/form/:formCode`

- **Service Class**: `Magento\Customer\Api\CustomerMetadataInterface`
- **Service Method**: `getAttributes`
- **Required Resources**: `Magento_Customer::customer`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `GET /V1/attributeMetadata/customer`

- **Service Class**: `Magento\Customer\Api\CustomerMetadataInterface`
- **Service Method**: `getAllAttributesMetadata`
- **Required Resources**: `Magento_Customer::customer`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `GET /V1/attributeMetadata/customer/custom`

- **Service Class**: `Magento\Customer\Api\CustomerMetadataInterface`
- **Service Method**: `getCustomAttributesMetadata`
- **Required Resources**: `Magento_Customer::customer`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `GET /V1/attributeMetadata/customerAddress/attribute/:attributeCode`

- **Service Class**: `Magento\Customer\Api\AddressMetadataInterface`
- **Service Method**: `getAttributeMetadata`
- **Required Resources**: `Magento_Customer::customer`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `GET /V1/attributeMetadata/customerAddress/form/:formCode`

- **Service Class**: `Magento\Customer\Api\AddressMetadataInterface`
- **Service Method**: `getAttributes`
- **Required Resources**: `Magento_Customer::customer`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `GET /V1/attributeMetadata/customerAddress`

- **Service Class**: `Magento\Customer\Api\AddressMetadataInterface`
- **Service Method**: `getAllAttributesMetadata`
- **Required Resources**: `Magento_Customer::customer`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `GET /V1/attributeMetadata/customerAddress/custom`

- **Service Class**: `Magento\Customer\Api\AddressMetadataInterface`
- **Service Method**: `getCustomAttributesMetadata`
- **Required Resources**: `Magento_Customer::customer`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `GET /V1/customers/:customerId`

- **Service Class**: `Magento\Customer\Api\CustomerRepositoryInterface`
- **Service Method**: `getById`
- **Required Resources**: `Magento_Customer::customer`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `POST /V1/customers`

- **Service Class**: `Magento\Customer\Api\AccountManagementInterface`
- **Service Method**: `createAccount`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `PUT /V1/customers/:customerId`

- **Service Class**: `Magento\Customer\Api\CustomerRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Customer::manage`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `PUT /V1/customers/me`

- **Service Class**: `Magento\Customer\Api\CustomerRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `GET /V1/customers/me`

- **Service Class**: `Magento\Customer\Api\CustomerRepositoryInterface`
- **Service Method**: `getById`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `PUT /V1/customers/me/activate`

- **Service Class**: `Magento\Customer\Api\AccountManagementInterface`
- **Service Method**: `activateById`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `GET /V1/customers/search`

- **Service Class**: `Magento\Customer\Api\CustomerRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Customer::customer`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `PUT /V1/customers/:email/activate`

- **Service Class**: `Magento\Customer\Api\AccountManagementInterface`
- **Service Method**: `activate`
- **Required Resources**: `Magento_Customer::manage`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `PUT /V1/customers/me/password`

- **Service Class**: `Magento\Customer\Api\AccountManagementInterface`
- **Service Method**: `changePasswordById`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `GET /V1/customers/:customerId/password/resetLinkToken/:resetPasswordLinkToken`

- **Service Class**: `Magento\Customer\Api\AccountManagementInterface`
- **Service Method**: `validateResetPasswordLinkToken`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `PUT /V1/customers/password`

- **Service Class**: `Magento\Customer\Api\AccountManagementInterface`
- **Service Method**: `initiatePasswordReset`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `POST /V1/customers/resetPassword`

- **Service Class**: `Magento\Customer\Api\AccountManagementInterface`
- **Service Method**: `resetPassword`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `GET /V1/customers/:customerId/confirm`

- **Service Class**: `Magento\Customer\Api\AccountManagementInterface`
- **Service Method**: `getConfirmationStatus`
- **Required Resources**: `Magento_Customer::manage`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `POST /V1/customers/confirm`

- **Service Class**: `Magento\Customer\Api\AccountManagementInterface`
- **Service Method**: `resendConfirmation`
- **Required Resources**: `Magento_Customer::manage`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `PUT /V1/customers/validate`

- **Service Class**: `Magento\Customer\Api\AccountManagementInterface`
- **Service Method**: `validate`
- **Required Resources**: `Magento_Customer::manage`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `GET /V1/customers/:customerId/permissions/readonly`

- **Service Class**: `Magento\Customer\Api\AccountManagementInterface`
- **Service Method**: `isReadonly`
- **Required Resources**: `Magento_Customer::customer`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `DELETE /V1/customers/:customerId`

- **Service Class**: `Magento\Customer\Api\CustomerRepositoryInterface`
- **Service Method**: `deleteById`
- **Required Resources**: `Magento_Customer::delete`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `POST /V1/customers/isEmailAvailable`

- **Service Class**: `Magento\Customer\Api\AccountManagementInterface`
- **Service Method**: `isEmailAvailable`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `GET /V1/customers/addresses/:addressId`

- **Service Class**: `Magento\Customer\Api\AddressRepositoryInterface`
- **Service Method**: `getById`
- **Required Resources**: `Magento_Customer::manage`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `GET /V1/customers/me/billingAddress`

- **Service Class**: `Magento\Customer\Api\AccountManagementInterface`
- **Service Method**: `getDefaultBillingAddress`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `GET /V1/customers/:customerId/billingAddress`

- **Service Class**: `Magento\Customer\Api\AccountManagementInterface`
- **Service Method**: `getDefaultBillingAddress`
- **Required Resources**: `Magento_Customer::manage`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `GET /V1/customers/me/shippingAddress`

- **Service Class**: `Magento\Customer\Api\AccountManagementInterface`
- **Service Method**: `getDefaultShippingAddress`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `GET /V1/customers/:customerId/shippingAddress`

- **Service Class**: `Magento\Customer\Api\AccountManagementInterface`
- **Service Method**: `getDefaultShippingAddress`
- **Required Resources**: `Magento_Customer::manage`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

#### `DELETE /V1/addresses/:addressId`

- **Service Class**: `Magento\Customer\Api\AddressRepositoryInterface`
- **Service Method**: `deleteById`
- **Required Resources**: `Magento_Customer::manage`
- **Definition File**: `vendor/magento/module-customer/etc/webapi.xml`

### Module: `magento/module-quote`

#### `POST /V1/customers/:customerId/carts`

- **Service Class**: `Magento\Quote\Api\CartManagementInterface`
- **Service Method**: `createEmptyCartForCustomer`
- **Required Resources**: `Magento_Cart::manage`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

---

## EAV Attributes

**Total Endpoints**: 5

### Module: `magento/module-eav`

#### `GET /V1/eav/attribute-sets/list`

- **Service Class**: `Magento\Eav\Api\AttributeSetRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Catalog::sets`
- **Definition File**: `vendor/magento/module-eav/etc/webapi.xml`

#### `GET /V1/eav/attribute-sets/:attributeSetId`

- **Service Class**: `Magento\Eav\Api\AttributeSetRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Catalog::sets`
- **Definition File**: `vendor/magento/module-eav/etc/webapi.xml`

#### `DELETE /V1/eav/attribute-sets/:attributeSetId`

- **Service Class**: `Magento\Eav\Api\AttributeSetRepositoryInterface`
- **Service Method**: `deleteById`
- **Required Resources**: `Magento_Catalog::sets`
- **Definition File**: `vendor/magento/module-eav/etc/webapi.xml`

#### `POST /V1/eav/attribute-sets`

- **Service Class**: `Magento\Eav\Api\AttributeSetManagementInterface`
- **Service Method**: `create`
- **Required Resources**: `Magento_Catalog::sets`
- **Definition File**: `vendor/magento/module-eav/etc/webapi.xml`

#### `PUT /V1/eav/attribute-sets/:attributeSetId`

- **Service Class**: `Magento\Eav\Api\AttributeSetRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Catalog::sets`
- **Definition File**: `vendor/magento/module-eav/etc/webapi.xml`

---

## Gift Messages

**Total Endpoints**: 4

### Module: `magento/module-gift-message`

#### `GET /V1/guest-carts/:cartId/gift-message`

- **Service Class**: `Magento\GiftMessage\Api\GuestCartRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-gift-message/etc/webapi.xml`

#### `GET /V1/guest-carts/:cartId/gift-message/:itemId`

- **Service Class**: `Magento\GiftMessage\Api\GuestItemRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-gift-message/etc/webapi.xml`

#### `POST /V1/guest-carts/:cartId/gift-message`

- **Service Class**: `Magento\GiftMessage\Api\GuestCartRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-gift-message/etc/webapi.xml`

#### `POST /V1/guest-carts/:cartId/gift-message/:itemId`

- **Service Class**: `Magento\GiftMessage\Api\GuestItemRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-gift-message/etc/webapi.xml`

---

## Integration

**Total Endpoints**: 4

### Module: `magento/module-integration`

#### `POST /V1/integration/admin/token`

- **Service Class**: `Magento\Integration\Api\AdminTokenServiceInterface`
- **Service Method**: `createAdminAccessToken`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-integration/etc/webapi.xml`

#### `POST /V1/integration/customer/token`

- **Service Class**: `Magento\Integration\Api\CustomerTokenServiceInterface`
- **Service Method**: `createCustomerAccessToken`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-integration/etc/webapi.xml`

#### `POST /V1/integration/customer/revoke-customer-token`

- **Service Class**: `Magento\Integration\Api\CustomerTokenServiceInterface`
- **Service Method**: `revokeCustomerAccessToken`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-integration/etc/webapi.xml`

### Module: `magento/module-two-factor-auth`

#### `POST /V1/integration/admin/token`

- **Service Class**: `Magento\TwoFactorAuth\Api\AdminTokenServiceInterface`
- **Service Method**: `createAdminAccessToken`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-two-factor-auth/etc/webapi.xml`

---

## Inventory

**Total Endpoints**: 27

### Module: `magento/module-inventory-api`

#### `GET /V1/inventory/sources`

- **Service Class**: `Magento\InventoryApi\Api\SourceRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_InventoryApi::source`
- **Definition File**: `vendor/magento/module-inventory-api/etc/webapi.xml`

#### `GET /V1/inventory/sources/:sourceCode`

- **Service Class**: `Magento\InventoryApi\Api\SourceRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_InventoryApi::source`
- **Definition File**: `vendor/magento/module-inventory-api/etc/webapi.xml`

#### `POST /V1/inventory/sources`

- **Service Class**: `Magento\InventoryApi\Api\SourceRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_InventoryApi::source_edit`
- **Definition File**: `vendor/magento/module-inventory-api/etc/webapi.xml`

#### `PUT /V1/inventory/sources/:sourceCode`

- **Service Class**: `Magento\InventoryApi\Api\SourceRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_InventoryApi::source_edit`
- **Definition File**: `vendor/magento/module-inventory-api/etc/webapi.xml`

#### `GET /V1/inventory/get-sources-assigned-to-stock-ordered-by-priority/:stockId`

- **Service Class**: `Magento\InventoryApi\Api\GetSourcesAssignedToStockOrderedByPriorityInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_InventoryApi::source`
- **Definition File**: `vendor/magento/module-inventory-api/etc/webapi.xml`

#### `GET /V1/inventory/stocks`

- **Service Class**: `Magento\InventoryApi\Api\StockRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_InventoryApi::stock`
- **Definition File**: `vendor/magento/module-inventory-api/etc/webapi.xml`

#### `GET /V1/inventory/stocks/:stockId`

- **Service Class**: `Magento\InventoryApi\Api\StockRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_InventoryApi::stock`
- **Definition File**: `vendor/magento/module-inventory-api/etc/webapi.xml`

#### `POST /V1/inventory/stocks`

- **Service Class**: `Magento\InventoryApi\Api\StockRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_InventoryApi::stock_edit`
- **Definition File**: `vendor/magento/module-inventory-api/etc/webapi.xml`

#### `DELETE /V1/inventory/stocks/:stockId`

- **Service Class**: `Magento\InventoryApi\Api\StockRepositoryInterface`
- **Service Method**: `deleteById`
- **Required Resources**: `Magento_InventoryApi::stock_delete`
- **Definition File**: `vendor/magento/module-inventory-api/etc/webapi.xml`

#### `PUT /V1/inventory/stocks/:stockId`

- **Service Class**: `Magento\InventoryApi\Api\StockRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_InventoryApi::stock_edit`
- **Definition File**: `vendor/magento/module-inventory-api/etc/webapi.xml`

#### `GET /V1/inventory/stock-source-links`

- **Service Class**: `Magento\InventoryApi\Api\GetStockSourceLinksInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_InventoryApi::stock_source_link`
- **Definition File**: `vendor/magento/module-inventory-api/etc/webapi.xml`

#### `POST /V1/inventory/stock-source-links`

- **Service Class**: `Magento\InventoryApi\Api\StockSourceLinksSaveInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_InventoryApi::stock_source_link`
- **Definition File**: `vendor/magento/module-inventory-api/etc/webapi.xml`

#### `POST /V1/inventory/stock-source-links-delete`

- **Service Class**: `Magento\InventoryApi\Api\StockSourceLinksDeleteInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_InventoryApi::stock_source_link`
- **Definition File**: `vendor/magento/module-inventory-api/etc/webapi.xml`

#### `GET /V1/inventory/source-items`

- **Service Class**: `Magento\InventoryApi\Api\SourceItemRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_InventoryApi::source`
- **Definition File**: `vendor/magento/module-inventory-api/etc/webapi.xml`

#### `POST /V1/inventory/source-items`

- **Service Class**: `Magento\InventoryApi\Api\SourceItemsSaveInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_InventoryApi::stock_source_item_assign`
- **Definition File**: `vendor/magento/module-inventory-api/etc/webapi.xml`

#### `POST /V1/inventory/source-items-delete`

- **Service Class**: `Magento\InventoryApi\Api\SourceItemsDeleteInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_InventoryApi::stock_source_item_assign`
- **Definition File**: `vendor/magento/module-inventory-api/etc/webapi.xml`

### Module: `magento/module-inventory-distance-based-source-selection-api`

#### `GET /V1/inventory/get-distance-provider-code`

- **Service Class**: `Magento\InventoryDistanceBasedSourceSelectionApi\Api\GetDistanceProviderCodeInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_InventoryApi::source`
- **Definition File**: `vendor/magento/module-inventory-distance-based-source-selection-api/etc/webapi.xml`

#### `GET /V1/inventory/get-distance`

- **Service Class**: `Magento\InventoryDistanceBasedSourceSelectionApi\Api\GetDistanceInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_InventoryApi::source`
- **Definition File**: `vendor/magento/module-inventory-distance-based-source-selection-api/etc/webapi.xml`

#### `GET /V1/inventory/get-latlng-from-address`

- **Service Class**: `Magento\InventoryDistanceBasedSourceSelectionApi\Api\GetLatLngFromAddressInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_InventoryApi::source`
- **Definition File**: `vendor/magento/module-inventory-distance-based-source-selection-api/etc/webapi.xml`

#### `GET /V1/inventory/get-latslngs-from-address`

- **Service Class**: `Magento\InventoryDistanceBasedSourceSelectionApi\Api\GetLatsLngsFromAddressInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_InventoryApi::source`
- **Definition File**: `vendor/magento/module-inventory-distance-based-source-selection-api/etc/webapi.xml`

### Module: `magento/module-inventory-export-stock-api`

#### `GET /V1/inventory/export-stock-salable-qty/:salesChannelType/:salesChannelCode`

- **Service Class**: `Magento\InventoryExportStockApi\Api\ExportStockSalableQtyInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_InventoryApi::stock`
- **Definition File**: `vendor/magento/module-inventory-export-stock-api/etc/webapi.xml`

#### `GET /V1/inventory/dump-stock-index-data/:salesChannelType/:salesChannelCode`

- **Service Class**: `Magento\InventoryExportStockApi\Api\ExportStockIndexDataInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_InventoryApi::stock`
- **Definition File**: `vendor/magento/module-inventory-export-stock-api/etc/webapi.xml`

### Module: `magento/module-inventory-low-quantity-notification-api`

#### `GET /V1/inventory/low-quantity-notification/:sourceCode/:sku`

- **Service Class**: `Magento\InventoryLowQuantityNotificationApi\Api\GetSourceItemConfigurationInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_InventoryLowQuantityNotificationApi::low_quantity_notification`
- **Definition File**: `vendor/magento/module-inventory-low-quantity-notification-api/etc/webapi.xml`

#### `POST /V1/inventory/low-quantity-notification`

- **Service Class**: `Magento\InventoryLowQuantityNotificationApi\Api\SourceItemConfigurationsSaveInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_InventoryLowQuantityNotificationApi::stock_create_low_quantity_notification`
- **Definition File**: `vendor/magento/module-inventory-low-quantity-notification-api/etc/webapi.xml`

#### `POST /V1/inventory/low-quantity-notifications-delete`

- **Service Class**: `Magento\InventoryLowQuantityNotificationApi\Api\DeleteSourceItemsConfigurationInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_InventoryLowQuantityNotificationApi::stock_delete_low_quantity_notification`
- **Definition File**: `vendor/magento/module-inventory-low-quantity-notification-api/etc/webapi.xml`

### Module: `magento/module-inventory-source-selection-api`

#### `GET /V1/inventory/source-selection-algorithm-list`

- **Service Class**: `Magento\InventorySourceSelectionApi\Api\GetSourceSelectionAlgorithmListInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_InventorySourceSelectionApi::source_selection_algorithm`
- **Definition File**: `vendor/magento/module-inventory-source-selection-api/etc/webapi.xml`

#### `POST /V1/inventory/source-selection-algorithm-result`

- **Service Class**: `Magento\InventorySourceSelectionApi\Api\SourceSelectionServiceInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_InventorySourceSelectionApi::source_selection_algorithm_post`
- **Definition File**: `vendor/magento/module-inventory-source-selection-api/etc/webapi.xml`

---

## Orders & Sales

**Total Endpoints**: 65

### Module: `magento/module-inventory-in-store-pickup-sales-api`

#### `POST /V1/order/notify-orders-are-ready-for-pickup`

- **Service Class**: `Magento\InventoryInStorePickupSalesApi\Api\NotifyOrdersAreReadyForPickupInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_InventoryInStorePickupApi::notify_orders_are_ready_for_pickup`
- **Definition File**: `vendor/magento/module-inventory-in-store-pickup-sales-api/etc/webapi.xml`

### Module: `magento/module-inventory-sales-api`

#### `GET /V1/inventory/get-product-salable-quantity/:sku/:stockId`

- **Service Class**: `Magento\InventorySalesApi\Api\GetProductSalableQtyInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_InventorySalesApi::stock`
- **Definition File**: `vendor/magento/module-inventory-sales-api/etc/webapi.xml`

#### `GET /V1/inventory/is-product-salable/:sku/:stockId`

- **Service Class**: `Magento\InventorySalesApi\Api\IsProductSalableInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_InventorySalesApi::stock`
- **Definition File**: `vendor/magento/module-inventory-sales-api/etc/webapi.xml`

#### `GET /V1/inventory/are-products-salable`

- **Service Class**: `Magento\InventorySalesApi\Api\AreProductsSalableInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_InventorySalesApi::stock`
- **Definition File**: `vendor/magento/module-inventory-sales-api/etc/webapi.xml`

#### `GET /V1/inventory/is-product-salable-for-requested-qty/:sku/:stockId/:requestedQty`

- **Service Class**: `Magento\InventorySalesApi\Api\IsProductSalableForRequestedQtyInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_InventorySalesApi::stock`
- **Definition File**: `vendor/magento/module-inventory-sales-api/etc/webapi.xml`

#### `GET /V1/inventory/are-product-salable-for-requested-qty/`

- **Service Class**: `Magento\InventorySalesApi\Api\AreProductsSalableForRequestedQtyInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_InventorySalesApi::stock`
- **Definition File**: `vendor/magento/module-inventory-sales-api/etc/webapi.xml`

#### `GET /V1/inventory/stock-resolver/:type/:code`

- **Service Class**: `Magento\InventorySalesApi\Api\StockResolverInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_InventorySalesApi::stock`
- **Definition File**: `vendor/magento/module-inventory-sales-api/etc/webapi.xml`

### Module: `magento/module-sales`

#### `GET /V1/orders/:id`

- **Service Class**: `Magento\Sales\Api\OrderRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Sales::actions_view`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `GET /V1/orders`

- **Service Class**: `Magento\Sales\Api\OrderRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Sales::actions_view`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `GET /V1/orders/:id/statuses`

- **Service Class**: `Magento\Sales\Api\OrderManagementInterface`
- **Service Method**: `getStatus`
- **Required Resources**: `Magento_Sales::actions_view`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `POST /V1/orders/:id/cancel`

- **Service Class**: `Magento\Sales\Api\OrderManagementInterface`
- **Service Method**: `cancel`
- **Required Resources**: `Magento_Sales::cancel`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `POST /V1/orders/:id/emails`

- **Service Class**: `Magento\Sales\Api\OrderManagementInterface`
- **Service Method**: `notify`
- **Required Resources**: `Magento_Sales::emails`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `POST /V1/orders/:id/hold`

- **Service Class**: `Magento\Sales\Api\OrderManagementInterface`
- **Service Method**: `hold`
- **Required Resources**: `Magento_Sales::hold`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `POST /V1/orders/:id/unhold`

- **Service Class**: `Magento\Sales\Api\OrderManagementInterface`
- **Service Method**: `unHold`
- **Required Resources**: `Magento_Sales::unhold`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `POST /V1/orders/:id/comments`

- **Service Class**: `Magento\Sales\Api\OrderManagementInterface`
- **Service Method**: `addComment`
- **Required Resources**: `Magento_Sales::comment`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `GET /V1/orders/:id/comments`

- **Service Class**: `Magento\Sales\Api\OrderManagementInterface`
- **Service Method**: `getCommentsList`
- **Required Resources**: `Magento_Sales::actions_view`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `PUT /V1/orders/create`

- **Service Class**: `Magento\Sales\Api\OrderRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Sales::create`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `PUT /V1/orders/:parent_id`

- **Service Class**: `Magento\Sales\Api\OrderAddressRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Sales::create`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `GET /V1/orders/items/:id`

- **Service Class**: `Magento\Sales\Api\OrderItemRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Sales::actions_view`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `GET /V1/orders/items`

- **Service Class**: `Magento\Sales\Api\OrderItemRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Sales::actions_view`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `GET /V1/invoices/:id`

- **Service Class**: `Magento\Sales\Api\InvoiceRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Sales::sales_invoice`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `GET /V1/invoices`

- **Service Class**: `Magento\Sales\Api\InvoiceRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Sales::sales_invoice`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `GET /V1/invoices/:id/comments`

- **Service Class**: `Magento\Sales\Api\InvoiceManagementInterface`
- **Service Method**: `getCommentsList`
- **Required Resources**: `Magento_Sales::sales_invoice`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `POST /V1/invoices/:id/emails`

- **Service Class**: `Magento\Sales\Api\InvoiceManagementInterface`
- **Service Method**: `notify`
- **Required Resources**: `Magento_Sales::sales_invoice`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `POST /V1/invoices/:id/void`

- **Service Class**: `Magento\Sales\Api\InvoiceManagementInterface`
- **Service Method**: `setVoid`
- **Required Resources**: `Magento_Sales::sales_invoice`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `POST /V1/invoices/:id/capture`

- **Service Class**: `Magento\Sales\Api\InvoiceManagementInterface`
- **Service Method**: `setCapture`
- **Required Resources**: `Magento_Sales::sales_invoice`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `POST /V1/invoices/comments`

- **Service Class**: `Magento\Sales\Api\InvoiceCommentRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Sales::sales_invoice`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `POST /V1/invoices/`

- **Service Class**: `Magento\Sales\Api\InvoiceRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Sales::sales_invoice`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `POST /V1/invoice/:invoiceId/refund`

- **Service Class**: `Magento\Sales\Api\RefundInvoiceInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_Sales::sales_invoice`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `GET /V1/creditmemo/:id/comments`

- **Service Class**: `Magento\Sales\Api\CreditmemoManagementInterface`
- **Service Method**: `getCommentsList`
- **Required Resources**: `Magento_Sales::sales_creditmemo`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `GET /V1/creditmemos`

- **Service Class**: `Magento\Sales\Api\CreditmemoRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Sales::sales_creditmemo`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `GET /V1/creditmemo/:id`

- **Service Class**: `Magento\Sales\Api\CreditmemoRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Sales::sales_creditmemo`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `PUT /V1/creditmemo/:id`

- **Service Class**: `Magento\Sales\Api\CreditmemoManagementInterface`
- **Service Method**: `cancel`
- **Required Resources**: `Magento_Sales::sales_creditmemo`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `POST /V1/creditmemo/:id/emails`

- **Service Class**: `Magento\Sales\Api\CreditmemoManagementInterface`
- **Service Method**: `notify`
- **Required Resources**: `Magento_Sales::sales_creditmemo`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `POST /V1/creditmemo/refund`

- **Service Class**: `Magento\Sales\Api\CreditmemoManagementInterface`
- **Service Method**: `refund`
- **Required Resources**: `Magento_Sales::sales_creditmemo`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `POST /V1/creditmemo/:id/comments`

- **Service Class**: `Magento\Sales\Api\CreditmemoCommentRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Sales::sales_creditmemo`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `POST /V1/creditmemo`

- **Service Class**: `Magento\Sales\Api\CreditmemoRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Sales::sales_creditmemo`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `POST /V1/order/:orderId/refund`

- **Service Class**: `Magento\Sales\Api\RefundOrderInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_Sales::creditmemo`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `GET /V1/shipment/:id`

- **Service Class**: `Magento\Sales\Api\ShipmentRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Sales::shipment`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `GET /V1/shipments`

- **Service Class**: `Magento\Sales\Api\ShipmentRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Sales::shipment`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `GET /V1/shipment/:id/comments`

- **Service Class**: `Magento\Sales\Api\ShipmentManagementInterface`
- **Service Method**: `getCommentsList`
- **Required Resources**: `Magento_Sales::shipment`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `POST /V1/shipment/:id/comments`

- **Service Class**: `Magento\Sales\Api\ShipmentCommentRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Sales::shipment`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `POST /V1/shipment/:id/emails`

- **Service Class**: `Magento\Sales\Api\ShipmentManagementInterface`
- **Service Method**: `notify`
- **Required Resources**: `Magento_Sales::shipment`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `POST /V1/shipment/track`

- **Service Class**: `Magento\Sales\Api\ShipmentTrackRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Sales::shipment`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `DELETE /V1/shipment/track/:id`

- **Service Class**: `Magento\Sales\Api\ShipmentTrackRepositoryInterface`
- **Service Method**: `deleteById`
- **Required Resources**: `Magento_Sales::shipment`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `POST /V1/shipment/`

- **Service Class**: `Magento\Sales\Api\ShipmentRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Sales::shipment`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `GET /V1/shipment/:id/label`

- **Service Class**: `Magento\Sales\Api\ShipmentManagementInterface`
- **Service Method**: `getLabel`
- **Required Resources**: `Magento_Sales::shipment`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `POST /V1/order/:orderId/ship`

- **Service Class**: `Magento\Sales\Api\ShipOrderInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_Sales::ship`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `POST /V1/orders`

- **Service Class**: `Magento\Sales\Api\OrderRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Sales::create`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `GET /V1/transactions/:id`

- **Service Class**: `Magento\Sales\Api\TransactionRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Sales::transactions_fetch`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `GET /V1/transactions`

- **Service Class**: `Magento\Sales\Api\TransactionRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Sales::transactions_fetch`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

#### `POST /V1/order/:orderId/invoice`

- **Service Class**: `Magento\Sales\Api\InvoiceOrderInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_Sales::invoice`
- **Definition File**: `vendor/magento/module-sales/etc/webapi.xml`

### Module: `magento/module-sales-rule`

#### `GET /V1/salesRules/:ruleId`

- **Service Class**: `Magento\SalesRule\Api\RuleRepositoryInterface`
- **Service Method**: `getById`
- **Required Resources**: `Magento_SalesRule::quote`
- **Definition File**: `vendor/magento/module-sales-rule/etc/webapi.xml`

#### `GET /V1/salesRules/search`

- **Service Class**: `Magento\SalesRule\Api\RuleRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_SalesRule::quote`
- **Definition File**: `vendor/magento/module-sales-rule/etc/webapi.xml`

#### `POST /V1/salesRules`

- **Service Class**: `Magento\SalesRule\Api\RuleRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_SalesRule::quote`
- **Definition File**: `vendor/magento/module-sales-rule/etc/webapi.xml`

#### `PUT /V1/salesRules/:ruleId`

- **Service Class**: `Magento\SalesRule\Api\RuleRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_SalesRule::quote`
- **Definition File**: `vendor/magento/module-sales-rule/etc/webapi.xml`

#### `DELETE /V1/salesRules/:ruleId`

- **Service Class**: `Magento\SalesRule\Api\RuleRepositoryInterface`
- **Service Method**: `deleteById`
- **Required Resources**: `Magento_SalesRule::quote`
- **Definition File**: `vendor/magento/module-sales-rule/etc/webapi.xml`

#### `GET /V1/coupons/:couponId`

- **Service Class**: `Magento\SalesRule\Api\CouponRepositoryInterface`
- **Service Method**: `getById`
- **Required Resources**: `Magento_SalesRule::quote`
- **Definition File**: `vendor/magento/module-sales-rule/etc/webapi.xml`

#### `GET /V1/coupons/search`

- **Service Class**: `Magento\SalesRule\Api\CouponRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_SalesRule::quote`
- **Definition File**: `vendor/magento/module-sales-rule/etc/webapi.xml`

#### `POST /V1/coupons`

- **Service Class**: `Magento\SalesRule\Api\CouponRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_SalesRule::quote`
- **Definition File**: `vendor/magento/module-sales-rule/etc/webapi.xml`

#### `PUT /V1/coupons/:couponId`

- **Service Class**: `Magento\SalesRule\Api\CouponRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_SalesRule::quote`
- **Definition File**: `vendor/magento/module-sales-rule/etc/webapi.xml`

#### `DELETE /V1/coupons/:couponId`

- **Service Class**: `Magento\SalesRule\Api\CouponRepositoryInterface`
- **Service Method**: `deleteById`
- **Required Resources**: `Magento_SalesRule::quote`
- **Definition File**: `vendor/magento/module-sales-rule/etc/webapi.xml`

#### `POST /V1/coupons/generate`

- **Service Class**: `Magento\SalesRule\Api\CouponManagementInterface`
- **Service Method**: `generate`
- **Required Resources**: `Magento_SalesRule::quote`
- **Definition File**: `vendor/magento/module-sales-rule/etc/webapi.xml`

#### `POST /V1/coupons/deleteByIds`

- **Service Class**: `Magento\SalesRule\Api\CouponManagementInterface`
- **Service Method**: `deleteByIds`
- **Required Resources**: `Magento_SalesRule::quote`
- **Definition File**: `vendor/magento/module-sales-rule/etc/webapi.xml`

#### `POST /V1/coupons/deleteByCodes`

- **Service Class**: `Magento\SalesRule\Api\CouponManagementInterface`
- **Service Method**: `deleteByCodes`
- **Required Resources**: `Magento_SalesRule::quote`
- **Definition File**: `vendor/magento/module-sales-rule/etc/webapi.xml`

---

## Other

**Total Endpoints**: 6

### Module: `magento/module-adobe-stock-asset`

#### `DELETE /V1/adobestock/asset/:id`

- **Service Class**: `Magento\AdobeStockAssetApi\Api\AssetRepositoryInterface`
- **Service Method**: `deleteById`
- **Required Resources**: `Magento_AdobeStockAsset::actions_delete`
- **Definition File**: `vendor/magento/module-adobe-stock-asset/etc/webapi.xml`

#### `GET /V1/adobestock/asset/:id`

- **Service Class**: `Magento\AdobeStockAssetApi\Api\AssetRepositoryInterface`
- **Service Method**: `getById`
- **Required Resources**: `Magento_AdobeStockAsset::actions_get`
- **Definition File**: `vendor/magento/module-adobe-stock-asset/etc/webapi.xml`

#### `GET /V1/adobestock/asset/list`

- **Service Class**: `Magento\AdobeStockAssetApi\Api\GetAssetListInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_AdobeStockAsset::actions_view`
- **Definition File**: `vendor/magento/module-adobe-stock-asset/etc/webapi.xml`

### Module: `magento/module-analytics`

#### `GET /V1/analytics/link`

- **Service Class**: `Magento\Analytics\Api\LinkProviderInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Analytics::analytics_api`
- **Definition File**: `vendor/magento/module-analytics/etc/webapi.xml`

### Module: `magento/module-backend`

#### `GET /V1/modules`

- **Service Class**: `Magento\Backend\Service\V1\ModuleServiceInterface`
- **Service Method**: `getModules`
- **Required Resources**: `Magento_Backend::admin`
- **Definition File**: `vendor/magento/module-backend/etc/webapi.xml`

### Module: `paypal/module-braintree-core`

#### `GET /V1/applepay/auth`

- **Service Class**: `PayPal\Braintree\Api\AuthInterface`
- **Service Method**: `get`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/paypal/module-braintree-core/etc/webapi.xml`

---

## Products & Catalog

**Total Endpoints**: 96

### Module: `divante/magento2-review-api`

#### `GET /V1/products/:sku/reviews`

- **Service Class**: `Divante\ReviewApi\Api\GetProductReviewsInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_Review::reviews_all`
- **Definition File**: `vendor/divante/magento2-review-api/src/etc/webapi.xml`

### Module: `magento/module-catalog`

#### `POST /V1/products`

- **Service Class**: `Magento\Catalog\Api\ProductRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `PUT /V1/products/:sku`

- **Service Class**: `Magento\Catalog\Api\ProductRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `DELETE /V1/products/:sku`

- **Service Class**: `Magento\Catalog\Api\ProductRepositoryInterface`
- **Service Method**: `deleteById`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `GET /V1/products`

- **Service Class**: `Magento\Catalog\Api\ProductRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `GET /V1/products/:sku`

- **Service Class**: `Magento\Catalog\Api\ProductRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `GET /V1/products/attributes/types`

- **Service Class**: `Magento\Catalog\Api\ProductAttributeTypesListInterface`
- **Service Method**: `getItems`
- **Required Resources**: `Magento_Catalog::attributes_attributes`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `GET /V1/products/attributes/:attributeCode`

- **Service Class**: `Magento\Catalog\Api\ProductAttributeRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Catalog::attributes_attributes`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `GET /V1/products/attributes`

- **Service Class**: `Magento\Catalog\Api\ProductAttributeRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Catalog::attributes_attributes`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `GET /V1/categories/attributes/:attributeCode`

- **Service Class**: `Magento\Catalog\Api\CategoryAttributeRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Catalog::attributes_attributes`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `GET /V1/categories/attributes`

- **Service Class**: `Magento\Catalog\Api\CategoryAttributeRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Catalog::attributes_attributes`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `GET /V1/categories/attributes/:attributeCode/options`

- **Service Class**: `Magento\Catalog\Api\CategoryAttributeOptionManagementInterface`
- **Service Method**: `getItems`
- **Required Resources**: `Magento_Catalog::attributes_attributes`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `POST /V1/products/attributes`

- **Service Class**: `Magento\Catalog\Api\ProductAttributeRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Catalog::attributes_attributes`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `PUT /V1/products/attributes/:attributeCode`

- **Service Class**: `Magento\Catalog\Api\ProductAttributeRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Catalog::attributes_attributes`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `DELETE /V1/products/attributes/:attributeCode`

- **Service Class**: `Magento\Catalog\Api\ProductAttributeRepositoryInterface`
- **Service Method**: `deleteById`
- **Required Resources**: `Magento_Catalog::attributes_attributes`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `GET /V1/products/types`

- **Service Class**: `Magento\Catalog\Api\ProductTypeListInterface`
- **Service Method**: `getProductTypes`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `GET /V1/products/attribute-sets/sets/list`

- **Service Class**: `Magento\Catalog\Api\AttributeSetRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Catalog::sets`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `GET /V1/products/attribute-sets/:attributeSetId`

- **Service Class**: `Magento\Catalog\Api\AttributeSetRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Catalog::sets`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `DELETE /V1/products/attribute-sets/:attributeSetId`

- **Service Class**: `Magento\Catalog\Api\AttributeSetRepositoryInterface`
- **Service Method**: `deleteById`
- **Required Resources**: `Magento_Catalog::sets`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `POST /V1/products/attribute-sets`

- **Service Class**: `Magento\Catalog\Api\AttributeSetManagementInterface`
- **Service Method**: `create`
- **Required Resources**: `Magento_Catalog::sets`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `PUT /V1/products/attribute-sets/:attributeSetId`

- **Service Class**: `Magento\Catalog\Api\AttributeSetRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Catalog::sets`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `GET /V1/products/attribute-sets/:attributeSetId/attributes`

- **Service Class**: `Magento\Catalog\Api\ProductAttributeManagementInterface`
- **Service Method**: `getAttributes`
- **Required Resources**: `Magento_Catalog::sets`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `POST /V1/products/attribute-sets/attributes`

- **Service Class**: `Magento\Catalog\Api\ProductAttributeManagementInterface`
- **Service Method**: `assign`
- **Required Resources**: `Magento_Catalog::sets`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `DELETE /V1/products/attribute-sets/:attributeSetId/attributes/:attributeCode`

- **Service Class**: `Magento\Catalog\Api\ProductAttributeManagementInterface`
- **Service Method**: `unassign`
- **Required Resources**: `Magento_Catalog::sets`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `GET /V1/products/attribute-sets/groups/list`

- **Service Class**: `Magento\Catalog\Api\ProductAttributeGroupRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Catalog::sets`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `POST /V1/products/attribute-sets/groups`

- **Service Class**: `Magento\Catalog\Api\ProductAttributeGroupRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Catalog::sets`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `PUT /V1/products/attribute-sets/:attributeSetId/groups`

- **Service Class**: `Magento\Catalog\Api\ProductAttributeGroupRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Catalog::sets`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `DELETE /V1/products/attribute-sets/groups/:groupId`

- **Service Class**: `Magento\Catalog\Api\ProductAttributeGroupRepositoryInterface`
- **Service Method**: `deleteById`
- **Required Resources**: `Magento_Catalog::sets`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `GET /V1/products/attributes/:attributeCode/options`

- **Service Class**: `Magento\Catalog\Api\ProductAttributeOptionManagementInterface`
- **Service Method**: `getItems`
- **Required Resources**: `Magento_Catalog::attributes_attributes`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `POST /V1/products/attributes/:attributeCode/options`

- **Service Class**: `Magento\Catalog\Api\ProductAttributeOptionManagementInterface`
- **Service Method**: `add`
- **Required Resources**: `Magento_Catalog::attributes_attributes`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `PUT /V1/products/attributes/:attributeCode/options/:optionId`

- **Service Class**: `Magento\Catalog\Api\ProductAttributeOptionUpdateInterface`
- **Service Method**: `update`
- **Required Resources**: `Magento_Catalog::attributes_attributes`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `DELETE /V1/products/attributes/:attributeCode/options/:optionId`

- **Service Class**: `Magento\Catalog\Api\ProductAttributeOptionManagementInterface`
- **Service Method**: `delete`
- **Required Resources**: `Magento_Catalog::attributes_attributes`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `GET /V1/products/media/types/:attributeSetName`

- **Service Class**: `Magento\Catalog\Api\ProductMediaAttributeManagementInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Catalog::attributes_attributes`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `GET /V1/products/:sku/media/:entryId`

- **Service Class**: `Magento\Catalog\Api\ProductAttributeMediaGalleryManagementInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Catalog::attributes_attributes`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `POST /V1/products/:sku/media`

- **Service Class**: `Magento\Catalog\Api\ProductAttributeMediaGalleryManagementInterface`
- **Service Method**: `create`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `PUT /V1/products/:sku/media/:entryId`

- **Service Class**: `Magento\Catalog\Api\ProductAttributeMediaGalleryManagementInterface`
- **Service Method**: `update`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `DELETE /V1/products/:sku/media/:entryId`

- **Service Class**: `Magento\Catalog\Api\ProductAttributeMediaGalleryManagementInterface`
- **Service Method**: `remove`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `GET /V1/products/:sku/media`

- **Service Class**: `Magento\Catalog\Api\ProductAttributeMediaGalleryManagementInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `GET /V1/products/:sku/group-prices/:customerGroupId/tiers`

- **Service Class**: `Magento\Catalog\Api\ProductTierPriceManagementInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `POST /V1/products/:sku/group-prices/:customerGroupId/tiers/:qty/price/:price`

- **Service Class**: `Magento\Catalog\Api\ProductTierPriceManagementInterface`
- **Service Method**: `add`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `DELETE /V1/products/:sku/group-prices/:customerGroupId/tiers/:qty`

- **Service Class**: `Magento\Catalog\Api\ProductTierPriceManagementInterface`
- **Service Method**: `remove`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `POST /V1/products/tier-prices-information`

- **Service Class**: `Magento\Catalog\Api\TierPriceStorageInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `POST /V1/products/tier-prices`

- **Service Class**: `Magento\Catalog\Api\TierPriceStorageInterface`
- **Service Method**: `update`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `PUT /V1/products/tier-prices`

- **Service Class**: `Magento\Catalog\Api\TierPriceStorageInterface`
- **Service Method**: `replace`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `POST /V1/products/tier-prices-delete`

- **Service Class**: `Magento\Catalog\Api\TierPriceStorageInterface`
- **Service Method**: `delete`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `POST /V1/products/base-prices-information`

- **Service Class**: `Magento\Catalog\Api\BasePriceStorageInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `POST /V1/products/base-prices`

- **Service Class**: `Magento\Catalog\Api\BasePriceStorageInterface`
- **Service Method**: `update`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `POST /V1/products/cost-information`

- **Service Class**: `Magento\Catalog\Api\CostStorageInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `POST /V1/products/cost`

- **Service Class**: `Magento\Catalog\Api\CostStorageInterface`
- **Service Method**: `update`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `POST /V1/products/cost-delete`

- **Service Class**: `Magento\Catalog\Api\CostStorageInterface`
- **Service Method**: `delete`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `POST /V1/products/special-price-information`

- **Service Class**: `Magento\Catalog\Api\SpecialPriceStorageInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `POST /V1/products/special-price`

- **Service Class**: `Magento\Catalog\Api\SpecialPriceStorageInterface`
- **Service Method**: `update`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `POST /V1/products/special-price-delete`

- **Service Class**: `Magento\Catalog\Api\SpecialPriceStorageInterface`
- **Service Method**: `delete`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `DELETE /V1/categories/:categoryId`

- **Service Class**: `Magento\Catalog\Api\CategoryRepositoryInterface`
- **Service Method**: `deleteByIdentifier`
- **Required Resources**: `Magento_Catalog::categories`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `GET /V1/categories/:categoryId`

- **Service Class**: `Magento\Catalog\Api\CategoryRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Catalog::categories`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `POST /V1/categories`

- **Service Class**: `Magento\Catalog\Api\CategoryRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Catalog::categories`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `GET /V1/categories`

- **Service Class**: `Magento\Catalog\Api\CategoryManagementInterface`
- **Service Method**: `getTree`
- **Required Resources**: `Magento_Catalog::categories`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `PUT /V1/categories/:id`

- **Service Class**: `Magento\Catalog\Api\CategoryRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Catalog::categories`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `PUT /V1/categories/:categoryId/move`

- **Service Class**: `Magento\Catalog\Api\CategoryManagementInterface`
- **Service Method**: `move`
- **Required Resources**: `Magento_Catalog::categories`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `GET /V1/categories/list`

- **Service Class**: `Magento\Catalog\Api\CategoryListInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Catalog::categories`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `GET /V1/products/options/types`

- **Service Class**: `Magento\Catalog\Api\ProductCustomOptionTypeListInterface`
- **Service Method**: `getItems`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `GET /V1/products/:sku/options`

- **Service Class**: `Magento\Catalog\Api\ProductCustomOptionRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `GET /V1/products/:sku/options/:optionId`

- **Service Class**: `Magento\Catalog\Api\ProductCustomOptionRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `POST /V1/products/options`

- **Service Class**: `Magento\Catalog\Api\ProductCustomOptionRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `PUT /V1/products/options/:optionId`

- **Service Class**: `Magento\Catalog\Api\ProductCustomOptionRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `DELETE /V1/products/:sku/options/:optionId`

- **Service Class**: `Magento\Catalog\Api\ProductCustomOptionRepositoryInterface`
- **Service Method**: `deleteByIdentifier`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `GET /V1/products/links/types`

- **Service Class**: `Magento\Catalog\Api\ProductLinkTypeListInterface`
- **Service Method**: `getItems`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `GET /V1/products/links/:type/attributes`

- **Service Class**: `Magento\Catalog\Api\ProductLinkTypeListInterface`
- **Service Method**: `getItemAttributes`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `GET /V1/products/:sku/links/:type`

- **Service Class**: `Magento\Catalog\Api\ProductLinkManagementInterface`
- **Service Method**: `getLinkedItemsByType`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `POST /V1/products/:sku/links`

- **Service Class**: `Magento\Catalog\Api\ProductLinkManagementInterface`
- **Service Method**: `setProductLinks`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `DELETE /V1/products/:sku/links/:type/:linkedProductSku`

- **Service Class**: `Magento\Catalog\Api\ProductLinkRepositoryInterface`
- **Service Method**: `deleteById`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `PUT /V1/products/:sku/links`

- **Service Class**: `Magento\Catalog\Api\ProductLinkRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Catalog::catalog`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `GET /V1/categories/:categoryId/products`

- **Service Class**: `Magento\Catalog\Api\CategoryLinkManagementInterface`
- **Service Method**: `getAssignedProducts`
- **Required Resources**: `Magento_Catalog::categories`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `POST /V1/categories/:categoryId/products`

- **Service Class**: `Magento\Catalog\Api\CategoryLinkRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Catalog::categories`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `PUT /V1/categories/:categoryId/products`

- **Service Class**: `Magento\Catalog\Api\CategoryLinkRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Catalog::categories`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `DELETE /V1/categories/:categoryId/products/:sku`

- **Service Class**: `Magento\Catalog\Api\CategoryLinkRepositoryInterface`
- **Service Method**: `deleteByIds`
- **Required Resources**: `Magento_Catalog::categories`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `POST /V1/products/:sku/websites`

- **Service Class**: `Magento\Catalog\Api\ProductWebsiteLinkRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `PUT /V1/products/:sku/websites`

- **Service Class**: `Magento\Catalog\Api\ProductWebsiteLinkRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `DELETE /V1/products/:sku/websites/:websiteId`

- **Service Class**: `Magento\Catalog\Api\ProductWebsiteLinkRepositoryInterface`
- **Service Method**: `deleteById`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

#### `GET /V1/products-render-info`

- **Service Class**: `Magento\Catalog\Api\ProductRenderListInterface`
- **Service Method**: `getList`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-catalog/etc/webapi.xml`

### Module: `magento/module-catalog-inventory`

#### `GET /V1/stockItems/:productSku`

- **Service Class**: `Magento\CatalogInventory\Api\StockRegistryInterface`
- **Service Method**: `getStockItemBySku`
- **Required Resources**: `Magento_Catalog::catalog_inventory`
- **Definition File**: `vendor/magento/module-catalog-inventory/etc/webapi.xml`

#### `PUT /V1/products/:productSku/stockItems/:itemId`

- **Service Class**: `Magento\CatalogInventory\Api\StockRegistryInterface`
- **Service Method**: `updateStockItemBySku`
- **Required Resources**: `Magento_Catalog::catalog_inventory`
- **Definition File**: `vendor/magento/module-catalog-inventory/etc/webapi.xml`

#### `GET /V1/stockItems/lowStock/`

- **Service Class**: `Magento\CatalogInventory\Api\StockRegistryInterface`
- **Service Method**: `getLowStockItems`
- **Required Resources**: `Magento_Catalog::catalog_inventory`
- **Definition File**: `vendor/magento/module-catalog-inventory/etc/webapi.xml`

#### `GET /V1/stockStatuses/:productSku`

- **Service Class**: `Magento\CatalogInventory\Api\StockRegistryInterface`
- **Service Method**: `getStockStatusBySku`
- **Required Resources**: `Magento_Catalog::catalog_inventory`
- **Definition File**: `vendor/magento/module-catalog-inventory/etc/webapi.xml`

### Module: `magento/module-downloadable`

#### `GET /V1/products/:sku/downloadable-links`

- **Service Class**: `Magento\Downloadable\Api\LinkRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Downloadable::downloadable`
- **Definition File**: `vendor/magento/module-downloadable/etc/webapi.xml`

#### `GET /V1/products/:sku/downloadable-links/samples`

- **Service Class**: `Magento\Downloadable\Api\SampleRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Downloadable::downloadable`
- **Definition File**: `vendor/magento/module-downloadable/etc/webapi.xml`

#### `POST /V1/products/:sku/downloadable-links`

- **Service Class**: `Magento\Downloadable\Api\LinkRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Downloadable::downloadable`
- **Definition File**: `vendor/magento/module-downloadable/etc/webapi.xml`

#### `PUT /V1/products/:sku/downloadable-links/:id`

- **Service Class**: `Magento\Downloadable\Api\LinkRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Downloadable::downloadable`
- **Definition File**: `vendor/magento/module-downloadable/etc/webapi.xml`

#### `DELETE /V1/products/downloadable-links/:id`

- **Service Class**: `Magento\Downloadable\Api\LinkRepositoryInterface`
- **Service Method**: `delete`
- **Required Resources**: `Magento_Downloadable::downloadable`
- **Definition File**: `vendor/magento/module-downloadable/etc/webapi.xml`

#### `POST /V1/products/:sku/downloadable-links/samples`

- **Service Class**: `Magento\Downloadable\Api\SampleRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Downloadable::downloadable`
- **Definition File**: `vendor/magento/module-downloadable/etc/webapi.xml`

#### `PUT /V1/products/:sku/downloadable-links/samples/:id`

- **Service Class**: `Magento\Downloadable\Api\SampleRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Downloadable::downloadable`
- **Definition File**: `vendor/magento/module-downloadable/etc/webapi.xml`

#### `DELETE /V1/products/downloadable-links/samples/:id`

- **Service Class**: `Magento\Downloadable\Api\SampleRepositoryInterface`
- **Service Method**: `delete`
- **Required Resources**: `Magento_Downloadable::downloadable`
- **Definition File**: `vendor/magento/module-downloadable/etc/webapi.xml`

### Module: `magento/module-inventory-catalog-api`

#### `POST /V1/inventory/bulk-product-source-assign`

- **Service Class**: `Magento\InventoryCatalogApi\Api\BulkSourceAssignInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-inventory-catalog-api/etc/webapi.xml`

#### `POST /V1/inventory/bulk-product-source-unassign`

- **Service Class**: `Magento\InventoryCatalogApi\Api\BulkSourceUnassignInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-inventory-catalog-api/etc/webapi.xml`

#### `POST /V1/inventory/bulk-product-source-transfer`

- **Service Class**: `Magento\InventoryCatalogApi\Api\BulkInventoryTransferInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-inventory-catalog-api/etc/webapi.xml`

#### `POST /V1/inventory/bulk-partial-source-transfer`

- **Service Class**: `Magento\InventoryCatalogApi\Api\BulkPartialInventoryTransferInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_Catalog::products`
- **Definition File**: `vendor/magento/module-inventory-catalog-api/etc/webapi.xml`

---

## Reviews

**Total Endpoints**: 5

### Module: `divante/magento2-review-api`

#### `GET /V1/reviews/:reviewId`

- **Service Class**: `Divante\ReviewApi\Api\ReviewRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Review::reviews_all`
- **Definition File**: `vendor/divante/magento2-review-api/src/etc/webapi.xml`

#### `PUT /V1/reviews/:id`

- **Service Class**: `Divante\ReviewApi\Api\ReviewRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Review::reviews_all`
- **Definition File**: `vendor/divante/magento2-review-api/src/etc/webapi.xml`

#### `POST /V1/reviews`

- **Service Class**: `Divante\ReviewApi\Api\ReviewRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Review::reviews_all`
- **Definition File**: `vendor/divante/magento2-review-api/src/etc/webapi.xml`

#### `DELETE /V1/reviews/:reviewId`

- **Service Class**: `Divante\ReviewApi\Api\ReviewRepositoryInterface`
- **Service Method**: `deleteById`
- **Required Resources**: `Magento_Review::reviews_all`
- **Definition File**: `vendor/divante/magento2-review-api/src/etc/webapi.xml`

#### `GET /V1/reviews`

- **Service Class**: `Divante\ReviewApi\Api\ReviewRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Review::reviews_all`
- **Definition File**: `vendor/divante/magento2-review-api/src/etc/webapi.xml`

---

## Search

**Total Endpoints**: 3

### Module: `magento/module-adobe-stock-asset`

#### `GET /V1/adobestock/asset/search`

- **Service Class**: `Magento\AdobeStockAssetApi\Api\AssetRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_AdobeStockImage::actions_view`
- **Definition File**: `vendor/magento/module-adobe-stock-asset/etc/webapi.xml`

### Module: `magento/module-adobe-stock-image`

#### `GET /V1/adobestock/search`

- **Service Class**: `Magento\AdobeStockImageApi\Api\GetImageListInterface`
- **Service Method**: `execute`
- **Required Resources**: `Magento_AdobeStockAsset::actions_view`
- **Definition File**: `vendor/magento/module-adobe-stock-image/etc/webapi.xml`

### Module: `magento/module-search`

#### `GET /V1/search`

- **Service Class**: `Magento\Search\Api\SearchInterface`
- **Service Method**: `search`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-search/etc/webapi.xml`

---

## Shopping Cart

**Total Endpoints**: 79

### Module: `magento/module-checkout`

#### `POST /V1/carts/mine/shipping-information`

- **Service Class**: `Magento\Checkout\Api\ShippingInformationManagementInterface`
- **Service Method**: `saveAddressInformation`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-checkout/etc/webapi.xml`

#### `POST /V1/carts/:cartId/shipping-information`

- **Service Class**: `Magento\Checkout\Api\ShippingInformationManagementInterface`
- **Service Method**: `saveAddressInformation`
- **Required Resources**: `Magento_Cart::manage`
- **Definition File**: `vendor/magento/module-checkout/etc/webapi.xml`

#### `POST /V1/carts/:cartId/totals-information`

- **Service Class**: `Magento\Checkout\Api\TotalsInformationManagementInterface`
- **Service Method**: `calculate`
- **Required Resources**: `Magento_Cart::manage`
- **Definition File**: `vendor/magento/module-checkout/etc/webapi.xml`

#### `POST /V1/carts/mine/totals-information`

- **Service Class**: `Magento\Checkout\Api\TotalsInformationManagementInterface`
- **Service Method**: `calculate`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-checkout/etc/webapi.xml`

#### `POST /V1/carts/mine/payment-information`

- **Service Class**: `Magento\Checkout\Api\PaymentInformationManagementInterface`
- **Service Method**: `savePaymentInformationAndPlaceOrder`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-checkout/etc/webapi.xml`

#### `GET /V1/carts/mine/payment-information`

- **Service Class**: `Magento\Checkout\Api\PaymentInformationManagementInterface`
- **Service Method**: `getPaymentInformation`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-checkout/etc/webapi.xml`

#### `POST /V1/carts/mine/set-payment-information`

- **Service Class**: `Magento\Checkout\Api\PaymentInformationManagementInterface`
- **Service Method**: `savePaymentInformation`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-checkout/etc/webapi.xml`

### Module: `magento/module-checkout-agreements`

#### `GET /V1/carts/licence`

- **Service Class**: `Magento\CheckoutAgreements\Api\CheckoutAgreementsRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Sales::sales`
- **Definition File**: `vendor/magento/module-checkout-agreements/etc/webapi.xml`

#### `GET /V1/carts/licence/list`

- **Service Class**: `Magento\CheckoutAgreements\Api\CheckoutAgreementsListInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Sales::sales`
- **Definition File**: `vendor/magento/module-checkout-agreements/etc/webapi.xml`

### Module: `magento/module-gift-message`

#### `GET /V1/carts/:cartId/gift-message`

- **Service Class**: `Magento\GiftMessage\Api\CartRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Sales::create`
- **Definition File**: `vendor/magento/module-gift-message/etc/webapi.xml`

#### `GET /V1/carts/:cartId/gift-message/:itemId`

- **Service Class**: `Magento\GiftMessage\Api\ItemRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Sales::create`
- **Definition File**: `vendor/magento/module-gift-message/etc/webapi.xml`

#### `POST /V1/carts/:cartId/gift-message`

- **Service Class**: `Magento\GiftMessage\Api\CartRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Sales::create`
- **Definition File**: `vendor/magento/module-gift-message/etc/webapi.xml`

#### `POST /V1/carts/:cartId/gift-message/:itemId`

- **Service Class**: `Magento\GiftMessage\Api\ItemRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Sales::create`
- **Definition File**: `vendor/magento/module-gift-message/etc/webapi.xml`

#### `GET /V1/carts/mine/gift-message`

- **Service Class**: `Magento\GiftMessage\Api\CartRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-gift-message/etc/webapi.xml`

#### `GET /V1/carts/mine/gift-message/:itemId`

- **Service Class**: `Magento\GiftMessage\Api\ItemRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-gift-message/etc/webapi.xml`

#### `POST /V1/carts/mine/gift-message`

- **Service Class**: `Magento\GiftMessage\Api\CartRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-gift-message/etc/webapi.xml`

#### `POST /V1/carts/mine/gift-message/:itemId`

- **Service Class**: `Magento\GiftMessage\Api\ItemRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-gift-message/etc/webapi.xml`

### Module: `magento/module-quote`

#### `GET /V1/carts/:cartId`

- **Service Class**: `Magento\Quote\Api\CartRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Cart::manage`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `GET /V1/carts/search`

- **Service Class**: `Magento\Quote\Api\CartRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Cart::manage`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `POST /V1/carts/`

- **Service Class**: `Magento\Quote\Api\CartManagementInterface`
- **Service Method**: `createEmptyCart`
- **Required Resources**: `Magento_Cart::manage`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `PUT /V1/carts/:cartId`

- **Service Class**: `Magento\Quote\Api\CartManagementInterface`
- **Service Method**: `assignCustomer`
- **Required Resources**: `Magento_Cart::manage`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `POST /V1/carts/mine`

- **Service Class**: `Magento\Quote\Api\CartManagementInterface`
- **Service Method**: `createEmptyCartForCustomer`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `GET /V1/carts/mine`

- **Service Class**: `Magento\Quote\Api\CartManagementInterface`
- **Service Method**: `getCartForCustomer`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `PUT /V1/carts/mine`

- **Service Class**: `Magento\Quote\Api\CartRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `PUT /V1/carts/mine/order`

- **Service Class**: `Magento\Quote\Api\CartManagementInterface`
- **Service Method**: `placeOrder`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `GET /V1/guest-carts/:cartId`

- **Service Class**: `Magento\Quote\Api\GuestCartRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `POST /V1/guest-carts`

- **Service Class**: `Magento\Quote\Api\GuestCartManagementInterface`
- **Service Method**: `createEmptyCart`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `PUT /V1/guest-carts/:cartId`

- **Service Class**: `Magento\Quote\Api\GuestCartManagementInterface`
- **Service Method**: `assignCustomer`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `PUT /V1/guest-carts/:cartId/order`

- **Service Class**: `Magento\Quote\Api\GuestCartManagementInterface`
- **Service Method**: `placeOrder`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `GET /V1/carts/:cartId/shipping-methods`

- **Service Class**: `Magento\Quote\Api\ShippingMethodManagementInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Cart::manage`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `POST /V1/carts/:cartId/estimate-shipping-methods`

- **Service Class**: `Magento\Quote\Api\ShipmentEstimationInterface`
- **Service Method**: `estimateByExtendedAddress`
- **Required Resources**: `Magento_Cart::manage`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `POST /V1/carts/:cartId/estimate-shipping-methods-by-address-id`

- **Service Class**: `Magento\Quote\Api\ShippingMethodManagementInterface`
- **Service Method**: `estimateByAddressId`
- **Required Resources**: `Magento_Cart::manage`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `GET /V1/carts/mine/shipping-methods`

- **Service Class**: `Magento\Quote\Api\ShippingMethodManagementInterface`
- **Service Method**: `getList`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `POST /V1/carts/mine/estimate-shipping-methods`

- **Service Class**: `Magento\Quote\Api\ShipmentEstimationInterface`
- **Service Method**: `estimateByExtendedAddress`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `POST /V1/carts/mine/estimate-shipping-methods-by-address-id`

- **Service Class**: `Magento\Quote\Api\ShippingMethodManagementInterface`
- **Service Method**: `estimateByAddressId`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `GET /V1/guest-carts/:cartId/shipping-methods`

- **Service Class**: `Magento\Quote\Api\GuestShippingMethodManagementInterface`
- **Service Method**: `getList`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `POST /V1/guest-carts/:cartId/estimate-shipping-methods`

- **Service Class**: `Magento\Quote\Api\GuestShipmentEstimationInterface`
- **Service Method**: `estimateByExtendedAddress`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `GET /V1/carts/:cartId/items`

- **Service Class**: `Magento\Quote\Api\CartItemRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Cart::manage`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `POST /V1/carts/:quoteId/items`

- **Service Class**: `Magento\Quote\Api\CartItemRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Cart::manage`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `PUT /V1/carts/:cartId/items/:itemId`

- **Service Class**: `Magento\Quote\Api\CartItemRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Cart::manage`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `DELETE /V1/carts/:cartId/items/:itemId`

- **Service Class**: `Magento\Quote\Api\CartItemRepositoryInterface`
- **Service Method**: `deleteById`
- **Required Resources**: `Magento_Cart::manage`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `GET /V1/guest-carts/:cartId/items`

- **Service Class**: `Magento\Quote\Api\GuestCartItemRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `POST /V1/guest-carts/:cartId/items`

- **Service Class**: `Magento\Quote\Api\GuestCartItemRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `PUT /V1/guest-carts/:cartId/items/:itemId`

- **Service Class**: `Magento\Quote\Api\GuestCartItemRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `DELETE /V1/guest-carts/:cartId/items/:itemId`

- **Service Class**: `Magento\Quote\Api\GuestCartItemRepositoryInterface`
- **Service Method**: `deleteById`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `GET /V1/carts/mine/items`

- **Service Class**: `Magento\Quote\Api\CartItemRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `POST /V1/carts/mine/items`

- **Service Class**: `Magento\Quote\Api\CartItemRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `PUT /V1/carts/mine/items/:itemId`

- **Service Class**: `Magento\Quote\Api\CartItemRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `DELETE /V1/carts/mine/items/:itemId`

- **Service Class**: `Magento\Quote\Api\CartItemRepositoryInterface`
- **Service Method**: `deleteById`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `GET /V1/carts/:cartId/selected-payment-method`

- **Service Class**: `Magento\Quote\Api\PaymentMethodManagementInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Cart::manage`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `PUT /V1/carts/:cartId/selected-payment-method`

- **Service Class**: `Magento\Quote\Api\PaymentMethodManagementInterface`
- **Service Method**: `set`
- **Required Resources**: `Magento_Cart::manage`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `GET /V1/carts/:cartId/payment-methods`

- **Service Class**: `Magento\Quote\Api\PaymentMethodManagementInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Cart::manage`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `GET /V1/guest-carts/:cartId/selected-payment-method`

- **Service Class**: `Magento\Quote\Api\GuestPaymentMethodManagementInterface`
- **Service Method**: `get`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `PUT /V1/guest-carts/:cartId/selected-payment-method`

- **Service Class**: `Magento\Quote\Api\GuestPaymentMethodManagementInterface`
- **Service Method**: `set`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `GET /V1/guest-carts/:cartId/payment-methods`

- **Service Class**: `Magento\Quote\Api\GuestPaymentMethodManagementInterface`
- **Service Method**: `getList`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `GET /V1/carts/mine/selected-payment-method`

- **Service Class**: `Magento\Quote\Api\PaymentMethodManagementInterface`
- **Service Method**: `get`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `PUT /V1/carts/mine/selected-payment-method`

- **Service Class**: `Magento\Quote\Api\PaymentMethodManagementInterface`
- **Service Method**: `set`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `GET /V1/carts/mine/payment-methods`

- **Service Class**: `Magento\Quote\Api\PaymentMethodManagementInterface`
- **Service Method**: `getList`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `GET /V1/carts/:cartId/billing-address`

- **Service Class**: `Magento\Quote\Api\BillingAddressManagementInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Cart::manage`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `POST /V1/carts/:cartId/billing-address`

- **Service Class**: `Magento\Quote\Api\BillingAddressManagementInterface`
- **Service Method**: `assign`
- **Required Resources**: `Magento_Cart::manage`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `GET /V1/guest-carts/:cartId/billing-address`

- **Service Class**: `Magento\Quote\Api\GuestBillingAddressManagementInterface`
- **Service Method**: `get`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `POST /V1/guest-carts/:cartId/billing-address`

- **Service Class**: `Magento\Quote\Api\GuestBillingAddressManagementInterface`
- **Service Method**: `assign`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `GET /V1/carts/mine/billing-address`

- **Service Class**: `Magento\Quote\Api\BillingAddressManagementInterface`
- **Service Method**: `get`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `POST /V1/carts/mine/billing-address`

- **Service Class**: `Magento\Quote\Api\BillingAddressManagementInterface`
- **Service Method**: `assign`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `GET /V1/carts/:cartId/coupons`

- **Service Class**: `Magento\Quote\Api\CouponManagementInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Cart::manage`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `PUT /V1/carts/:cartId/coupons/:couponCode`

- **Service Class**: `Magento\Quote\Api\CouponManagementInterface`
- **Service Method**: `set`
- **Required Resources**: `Magento_Cart::manage`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `DELETE /V1/carts/:cartId/coupons`

- **Service Class**: `Magento\Quote\Api\CouponManagementInterface`
- **Service Method**: `remove`
- **Required Resources**: `Magento_Cart::manage`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `GET /V1/guest-carts/:cartId/coupons`

- **Service Class**: `Magento\Quote\Api\GuestCouponManagementInterface`
- **Service Method**: `get`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `PUT /V1/guest-carts/:cartId/coupons/:couponCode`

- **Service Class**: `Magento\Quote\Api\GuestCouponManagementInterface`
- **Service Method**: `set`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `DELETE /V1/guest-carts/:cartId/coupons`

- **Service Class**: `Magento\Quote\Api\GuestCouponManagementInterface`
- **Service Method**: `remove`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `GET /V1/carts/mine/coupons`

- **Service Class**: `Magento\Quote\Api\CouponManagementInterface`
- **Service Method**: `get`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `PUT /V1/carts/mine/coupons/:couponCode`

- **Service Class**: `Magento\Quote\Api\CouponManagementInterface`
- **Service Method**: `set`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `DELETE /V1/carts/mine/coupons`

- **Service Class**: `Magento\Quote\Api\CouponManagementInterface`
- **Service Method**: `remove`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `PUT /V1/carts/:cartId/order`

- **Service Class**: `Magento\Quote\Api\CartManagementInterface`
- **Service Method**: `placeOrder`
- **Required Resources**: `Magento_Cart::manage`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `GET /V1/carts/:cartId/totals`

- **Service Class**: `Magento\Quote\Api\CartTotalRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Cart::manage`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `PUT /V1/guest-carts/:cartId/collect-totals`

- **Service Class**: `Magento\Quote\Api\GuestCartTotalManagementInterface`
- **Service Method**: `collectTotals`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `GET /V1/guest-carts/:cartId/totals`

- **Service Class**: `Magento\Quote\Api\GuestCartTotalRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `GET /V1/carts/mine/totals`

- **Service Class**: `Magento\Quote\Api\CartTotalRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

#### `PUT /V1/carts/mine/collect-totals`

- **Service Class**: `Magento\Quote\Api\CartTotalManagementInterface`
- **Service Method**: `collectTotals`
- **Required Resources**: `self`
- **Definition File**: `vendor/magento/module-quote/etc/webapi.xml`

---

## Store & Configuration

**Total Endpoints**: 8

### Module: `magento/module-directory`

#### `GET /V1/directory/currency`

- **Service Class**: `Magento\Directory\Api\CurrencyInformationAcquirerInterface`
- **Service Method**: `getCurrencyInfo`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-directory/etc/webapi.xml`

#### `GET /V1/directory/countries`

- **Service Class**: `Magento\Directory\Api\CountryInformationAcquirerInterface`
- **Service Method**: `getCountriesInfo`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-directory/etc/webapi.xml`

#### `GET /V1/directory/countries/:countryId`

- **Service Class**: `Magento\Directory\Api\CountryInformationAcquirerInterface`
- **Service Method**: `getCountryInfo`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-directory/etc/webapi.xml`

### Module: `magento/module-inventory-in-store-pickup-api`

#### `GET /V1/inventory/in-store-pickup/pickup-locations/`

- **Service Class**: `Magento\InventoryInStorePickupApi\Api\GetPickupLocationsInterface`
- **Service Method**: `execute`
- **Required Resources**: `anonymous`
- **Definition File**: `vendor/magento/module-inventory-in-store-pickup-api/etc/webapi.xml`

### Module: `magento/module-store`

#### `GET /V1/store/storeViews`

- **Service Class**: `Magento\Store\Api\StoreRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Backend::store`
- **Definition File**: `vendor/magento/module-store/etc/webapi.xml`

#### `GET /V1/store/storeGroups`

- **Service Class**: `Magento\Store\Api\GroupRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Backend::store`
- **Definition File**: `vendor/magento/module-store/etc/webapi.xml`

#### `GET /V1/store/websites`

- **Service Class**: `Magento\Store\Api\WebsiteRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Backend::store`
- **Definition File**: `vendor/magento/module-store/etc/webapi.xml`

#### `GET /V1/store/storeConfigs`

- **Service Class**: `Magento\Store\Api\StoreConfigManagerInterface`
- **Service Method**: `getStoreConfigs`
- **Required Resources**: `Magento_Backend::store`
- **Definition File**: `vendor/magento/module-store/etc/webapi.xml`

---

## Tax

**Total Endpoints**: 15

### Module: `magento/module-tax`

#### `POST /V1/taxRates`

- **Service Class**: `Magento\Tax\Api\TaxRateRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Tax::manage_tax`
- **Definition File**: `vendor/magento/module-tax/etc/webapi.xml`

#### `GET /V1/taxRates/:rateId`

- **Service Class**: `Magento\Tax\Api\TaxRateRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Tax::manage_tax`
- **Definition File**: `vendor/magento/module-tax/etc/webapi.xml`

#### `PUT /V1/taxRates`

- **Service Class**: `Magento\Tax\Api\TaxRateRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Tax::manage_tax`
- **Definition File**: `vendor/magento/module-tax/etc/webapi.xml`

#### `DELETE /V1/taxRates/:rateId`

- **Service Class**: `Magento\Tax\Api\TaxRateRepositoryInterface`
- **Service Method**: `deleteById`
- **Required Resources**: `Magento_Tax::manage_tax`
- **Definition File**: `vendor/magento/module-tax/etc/webapi.xml`

#### `GET /V1/taxRates/search`

- **Service Class**: `Magento\Tax\Api\TaxRateRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Tax::manage_tax`
- **Definition File**: `vendor/magento/module-tax/etc/webapi.xml`

#### `POST /V1/taxRules`

- **Service Class**: `Magento\Tax\Api\TaxRuleRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Tax::manage_tax`
- **Definition File**: `vendor/magento/module-tax/etc/webapi.xml`

#### `PUT /V1/taxRules`

- **Service Class**: `Magento\Tax\Api\TaxRuleRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Tax::manage_tax`
- **Definition File**: `vendor/magento/module-tax/etc/webapi.xml`

#### `DELETE /V1/taxRules/:ruleId`

- **Service Class**: `Magento\Tax\Api\TaxRuleRepositoryInterface`
- **Service Method**: `deleteById`
- **Required Resources**: `Magento_Tax::manage_tax`
- **Definition File**: `vendor/magento/module-tax/etc/webapi.xml`

#### `GET /V1/taxRules/:ruleId`

- **Service Class**: `Magento\Tax\Api\TaxRuleRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Tax::manage_tax`
- **Definition File**: `vendor/magento/module-tax/etc/webapi.xml`

#### `GET /V1/taxRules/search`

- **Service Class**: `Magento\Tax\Api\TaxRuleRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Tax::manage_tax`
- **Definition File**: `vendor/magento/module-tax/etc/webapi.xml`

#### `POST /V1/taxClasses`

- **Service Class**: `Magento\Tax\Api\TaxClassRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Tax::manage_tax`
- **Definition File**: `vendor/magento/module-tax/etc/webapi.xml`

#### `GET /V1/taxClasses/:taxClassId`

- **Service Class**: `Magento\Tax\Api\TaxClassRepositoryInterface`
- **Service Method**: `get`
- **Required Resources**: `Magento_Tax::manage_tax`
- **Definition File**: `vendor/magento/module-tax/etc/webapi.xml`

#### `PUT /V1/taxClasses/:classId`

- **Service Class**: `Magento\Tax\Api\TaxClassRepositoryInterface`
- **Service Method**: `save`
- **Required Resources**: `Magento_Tax::manage_tax`
- **Definition File**: `vendor/magento/module-tax/etc/webapi.xml`

#### `DELETE /V1/taxClasses/:taxClassId`

- **Service Class**: `Magento\Tax\Api\TaxClassRepositoryInterface`
- **Service Method**: `deleteById`
- **Required Resources**: `Magento_Tax::manage_tax`
- **Definition File**: `vendor/magento/module-tax/etc/webapi.xml`

#### `GET /V1/taxClasses/search`

- **Service Class**: `Magento\Tax\Api\TaxClassRepositoryInterface`
- **Service Method**: `getList`
- **Required Resources**: `Magento_Tax::manage_tax`
- **Definition File**: `vendor/magento/module-tax/etc/webapi.xml`

---

## Module Summary

| Module | API Count |
|--------|-----------|
| `magento/module-catalog` | 79 |
| `magento/module-quote` | 63 |
| `magento/module-sales` | 45 |
| `magento/module-customer` | 41 |
| `magento/module-two-factor-auth` | 26 |
| `magento/module-inventory-api` | 16 |
| `magento/module-tax` | 15 |
| `magento/module-sales-rule` | 13 |
| `magento/module-gift-message` | 12 |
| `magento/module-checkout` | 12 |
| `magento/module-cms` | 10 |
| `magento/module-bundle` | 10 |
| `magento/module-configurable-product` | 9 |
| `magento/module-downloadable` | 8 |
| `divante/magento2-review-api` | 6 |
| `magento/module-inventory-sales-api` | 6 |
| `magento/module-eav` | 5 |
| `magento/module-asynchronous-operations` | 4 |
| `magento/module-inventory-distance-based-source-selection-api` | 4 |
| `magento/module-inventory-catalog-api` | 4 |
| `magento/module-catalog-inventory` | 4 |
| `magento/module-store` | 4 |
| `magento/module-adobe-stock-asset` | 4 |
| `magento/module-directory` | 3 |
| `magento/module-integration` | 3 |
| `magento/module-inventory-low-quantity-notification-api` | 3 |
| `magento/module-inventory-source-selection-api` | 2 |
| `magento/module-inventory-export-stock-api` | 2 |
| `magento/module-checkout-agreements` | 2 |
| `paypal/module-braintree-core` | 1 |
| `magento/module-search` | 1 |
| `magento/module-inventory-in-store-pickup-sales-api` | 1 |
| `magento/module-adobe-stock-image` | 1 |
| `magento/module-backend` | 1 |
| `magento/module-inventory-in-store-pickup-api` | 1 |
| `magento/module-analytics` | 1 |

---

## Implementation Notes

### Magento 2 REST API Structure

The REST APIs are defined in `webapi.xml` files within each Magento module. Each API route maps to:

- **Service Interface**: A PHP interface that defines the contract
- **Service Implementation**: A PHP class that implements the interface
- **Resources**: ACL (Access Control List) resources that define permissions

### Authentication

Most APIs require authentication tokens:

- **Customer Token**: For customer-facing operations (obtained via `/V1/integration/customer/token`)
- **Admin Token**: For administrative operations (obtained via `/V1/integration/admin/token`)
- **Anonymous**: Some APIs are accessible without authentication

### Common API Patterns

- `GET /V1/resource` - List resources
- `GET /V1/resource/:id` - Get a specific resource
- `POST /V1/resource` - Create a new resource
- `PUT /V1/resource/:id` - Update a resource
- `DELETE /V1/resource/:id` - Delete a resource

### API Versioning

All APIs are under the `/V1/` namespace. Magento uses this versioning scheme to maintain backward compatibility.

---

*Generated automatically from webapi.xml definitions*
