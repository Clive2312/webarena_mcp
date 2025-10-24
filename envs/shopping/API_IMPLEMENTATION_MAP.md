# API Implementation File Mapping

This document maps REST API endpoints to their PHP implementation files.

**Total Service Classes**: 173

**Found Interface Files**: 109

---

## Module: `divante/magento2-review-api`

### Service: `Divante\ReviewApi\Api\GetProductReviewsInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `GET /V1/products/:sku/reviews`

### Service: `Divante\ReviewApi\Api\ReviewRepositoryInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 5
  - `GET /V1/reviews/:reviewId`
  - `PUT /V1/reviews/:id`
  - `POST /V1/reviews`
  - `DELETE /V1/reviews/:reviewId`
  - `GET /V1/reviews`

---

## Module: `magento/module-adobe-stock-asset`

### Service: `Magento\AdobeStockAssetApi\Api\AssetRepositoryInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 3
  - `DELETE /V1/adobestock/asset/:id`
  - `GET /V1/adobestock/asset/:id`
  - `GET /V1/adobestock/asset/search`

### Service: `Magento\AdobeStockAssetApi\Api\GetAssetListInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `GET /V1/adobestock/asset/list`

---

## Module: `magento/module-adobe-stock-image`

### Service: `Magento\AdobeStockImageApi\Api\GetImageListInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `GET /V1/adobestock/search`

---

## Module: `magento/module-analytics`

### Service: `Magento\Analytics\Api\LinkProviderInterface`

- **Interface File**: `vendor/magento/module-analytics/Api/LinkProviderInterface.php`
- **Implementation File**: `vendor/magento/module-analytics/Model/LinkProvider.php`
- **API Endpoints**: 1
  - `GET /V1/analytics/link`

---

## Module: `magento/module-asynchronous-operations`

### Service: `Magento\AsynchronousOperations\Api\BulkStatusInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 3
  - `GET /V1/bulk/:bulkUuid/detailed-status`
  - `GET /V1/bulk/:bulkUuid/status`
  - `GET /V1/bulk/:bulkUuid/operation-status/:status`

### Service: `Magento\AsynchronousOperations\Api\OperationRepositoryInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `GET /V1/bulk`

---

## Module: `magento/module-backend`

### Service: `Magento\Backend\Service\V1\ModuleServiceInterface`

- **Interface File**: `vendor/magento/module-backend/Service/V1/ModuleServiceInterface.php`
- **Implementation File**: `vendor/magento/module-backend/Service/V1/ModuleService.php`
- **API Endpoints**: 1
  - `GET /V1/modules`

---

## Module: `magento/module-bundle`

### Service: `Magento\Bundle\Api\ProductLinkManagementInterface`

- **Interface File**: `vendor/magento/module-bundle/Api/ProductLinkManagementInterface.php`
- **API Endpoints**: 4
  - `POST /V1/bundle-products/:sku/links/:optionId`
  - `PUT /V1/bundle-products/:sku/links/:id`
  - `GET /V1/bundle-products/:productSku/children`
  - `DELETE /V1/bundle-products/:sku/options/:optionId/children/:childSku`

### Service: `Magento\Bundle\Api\ProductOptionManagementInterface`

- **Interface File**: `vendor/magento/module-bundle/Api/ProductOptionManagementInterface.php`
- **API Endpoints**: 2
  - `POST /V1/bundle-products/options/add`
  - `PUT /V1/bundle-products/options/:optionId`

### Service: `Magento\Bundle\Api\ProductOptionRepositoryInterface`

- **Interface File**: `vendor/magento/module-bundle/Api/ProductOptionRepositoryInterface.php`
- **API Endpoints**: 3
  - `GET /V1/bundle-products/:sku/options/all`
  - `GET /V1/bundle-products/:sku/options/:optionId`
  - `DELETE /V1/bundle-products/:sku/options/:optionId`

### Service: `Magento\Bundle\Api\ProductOptionTypeListInterface`

- **Interface File**: `vendor/magento/module-bundle/Api/ProductOptionTypeListInterface.php`
- **API Endpoints**: 1
  - `GET /V1/bundle-products/options/types`

---

## Module: `magento/module-catalog`

### Service: `Magento\Catalog\Api\AttributeSetManagementInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/AttributeSetManagementInterface.php`
- **API Endpoints**: 1
  - `POST /V1/products/attribute-sets`

### Service: `Magento\Catalog\Api\AttributeSetRepositoryInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/AttributeSetRepositoryInterface.php`
- **API Endpoints**: 4
  - `GET /V1/products/attribute-sets/sets/list`
  - `GET /V1/products/attribute-sets/:attributeSetId`
  - `DELETE /V1/products/attribute-sets/:attributeSetId`
  - `PUT /V1/products/attribute-sets/:attributeSetId`

### Service: `Magento\Catalog\Api\BasePriceStorageInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/BasePriceStorageInterface.php`
- **API Endpoints**: 2
  - `POST /V1/products/base-prices-information`
  - `POST /V1/products/base-prices`

### Service: `Magento\Catalog\Api\CategoryAttributeOptionManagementInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/CategoryAttributeOptionManagementInterface.php`
- **API Endpoints**: 1
  - `GET /V1/categories/attributes/:attributeCode/options`

### Service: `Magento\Catalog\Api\CategoryAttributeRepositoryInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/CategoryAttributeRepositoryInterface.php`
- **API Endpoints**: 2
  - `GET /V1/categories/attributes/:attributeCode`
  - `GET /V1/categories/attributes`

### Service: `Magento\Catalog\Api\CategoryLinkManagementInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/CategoryLinkManagementInterface.php`
- **Implementation File**: `vendor/magento/module-catalog/Model/CategoryLinkManagement.php`
- **API Endpoints**: 1
  - `GET /V1/categories/:categoryId/products`

### Service: `Magento\Catalog\Api\CategoryLinkRepositoryInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/CategoryLinkRepositoryInterface.php`
- **Implementation File**: `vendor/magento/module-catalog/Model/CategoryLinkRepository.php`
- **API Endpoints**: 3
  - `POST /V1/categories/:categoryId/products`
  - `PUT /V1/categories/:categoryId/products`
  - `DELETE /V1/categories/:categoryId/products/:sku`

### Service: `Magento\Catalog\Api\CategoryListInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/CategoryListInterface.php`
- **Implementation File**: `vendor/magento/module-catalog/Model/CategoryList.php`
- **API Endpoints**: 1
  - `GET /V1/categories/list`

### Service: `Magento\Catalog\Api\CategoryManagementInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/CategoryManagementInterface.php`
- **Implementation File**: `vendor/magento/module-catalog/Model/CategoryManagement.php`
- **API Endpoints**: 2
  - `GET /V1/categories`
  - `PUT /V1/categories/:categoryId/move`

### Service: `Magento\Catalog\Api\CategoryRepositoryInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/CategoryRepositoryInterface.php`
- **Implementation File**: `vendor/magento/module-catalog/Model/CategoryRepository.php`
- **API Endpoints**: 4
  - `DELETE /V1/categories/:categoryId`
  - `GET /V1/categories/:categoryId`
  - `POST /V1/categories`
  - `PUT /V1/categories/:id`

### Service: `Magento\Catalog\Api\CostStorageInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/CostStorageInterface.php`
- **API Endpoints**: 3
  - `POST /V1/products/cost-information`
  - `POST /V1/products/cost`
  - `POST /V1/products/cost-delete`

### Service: `Magento\Catalog\Api\ProductAttributeGroupRepositoryInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/ProductAttributeGroupRepositoryInterface.php`
- **Implementation File**: `vendor/magento/module-catalog/Model/ProductAttributeGroupRepository.php`
- **API Endpoints**: 4
  - `GET /V1/products/attribute-sets/groups/list`
  - `POST /V1/products/attribute-sets/groups`
  - `PUT /V1/products/attribute-sets/:attributeSetId/groups`
  - `DELETE /V1/products/attribute-sets/groups/:groupId`

### Service: `Magento\Catalog\Api\ProductAttributeManagementInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/ProductAttributeManagementInterface.php`
- **API Endpoints**: 3
  - `GET /V1/products/attribute-sets/:attributeSetId/attributes`
  - `POST /V1/products/attribute-sets/attributes`
  - `DELETE /V1/products/attribute-sets/:attributeSetId/attributes/:attributeCode`

### Service: `Magento\Catalog\Api\ProductAttributeMediaGalleryManagementInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/ProductAttributeMediaGalleryManagementInterface.php`
- **API Endpoints**: 5
  - `GET /V1/products/:sku/media/:entryId`
  - `POST /V1/products/:sku/media`
  - `PUT /V1/products/:sku/media/:entryId`
  - `DELETE /V1/products/:sku/media/:entryId`
  - `GET /V1/products/:sku/media`

### Service: `Magento\Catalog\Api\ProductAttributeOptionManagementInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/ProductAttributeOptionManagementInterface.php`
- **API Endpoints**: 3
  - `GET /V1/products/attributes/:attributeCode/options`
  - `POST /V1/products/attributes/:attributeCode/options`
  - `DELETE /V1/products/attributes/:attributeCode/options/:optionId`

### Service: `Magento\Catalog\Api\ProductAttributeOptionUpdateInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/ProductAttributeOptionUpdateInterface.php`
- **API Endpoints**: 1
  - `PUT /V1/products/attributes/:attributeCode/options/:optionId`

### Service: `Magento\Catalog\Api\ProductAttributeRepositoryInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/ProductAttributeRepositoryInterface.php`
- **API Endpoints**: 5
  - `GET /V1/products/attributes/:attributeCode`
  - `GET /V1/products/attributes`
  - `POST /V1/products/attributes`
  - `PUT /V1/products/attributes/:attributeCode`
  - `DELETE /V1/products/attributes/:attributeCode`

### Service: `Magento\Catalog\Api\ProductAttributeTypesListInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/ProductAttributeTypesListInterface.php`
- **API Endpoints**: 1
  - `GET /V1/products/attributes/types`

### Service: `Magento\Catalog\Api\ProductCustomOptionRepositoryInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/ProductCustomOptionRepositoryInterface.php`
- **API Endpoints**: 5
  - `GET /V1/products/:sku/options`
  - `GET /V1/products/:sku/options/:optionId`
  - `POST /V1/products/options`
  - `PUT /V1/products/options/:optionId`
  - `DELETE /V1/products/:sku/options/:optionId`

### Service: `Magento\Catalog\Api\ProductCustomOptionTypeListInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/ProductCustomOptionTypeListInterface.php`
- **API Endpoints**: 1
  - `GET /V1/products/options/types`

### Service: `Magento\Catalog\Api\ProductLinkManagementInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/ProductLinkManagementInterface.php`
- **API Endpoints**: 2
  - `GET /V1/products/:sku/links/:type`
  - `POST /V1/products/:sku/links`

### Service: `Magento\Catalog\Api\ProductLinkRepositoryInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/ProductLinkRepositoryInterface.php`
- **API Endpoints**: 2
  - `DELETE /V1/products/:sku/links/:type/:linkedProductSku`
  - `PUT /V1/products/:sku/links`

### Service: `Magento\Catalog\Api\ProductLinkTypeListInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/ProductLinkTypeListInterface.php`
- **API Endpoints**: 2
  - `GET /V1/products/links/types`
  - `GET /V1/products/links/:type/attributes`

### Service: `Magento\Catalog\Api\ProductMediaAttributeManagementInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/ProductMediaAttributeManagementInterface.php`
- **API Endpoints**: 1
  - `GET /V1/products/media/types/:attributeSetName`

### Service: `Magento\Catalog\Api\ProductRenderListInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/ProductRenderListInterface.php`
- **Implementation File**: `vendor/magento/module-catalog/Model/ProductRenderList.php`
- **API Endpoints**: 1
  - `GET /V1/products-render-info`

### Service: `Magento\Catalog\Api\ProductRepositoryInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/ProductRepositoryInterface.php`
- **Implementation File**: `vendor/magento/module-catalog/Model/ProductRepository.php`
- **API Endpoints**: 5
  - `POST /V1/products`
  - `PUT /V1/products/:sku`
  - `DELETE /V1/products/:sku`
  - `GET /V1/products`
  - `GET /V1/products/:sku`

### Service: `Magento\Catalog\Api\ProductTierPriceManagementInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/ProductTierPriceManagementInterface.php`
- **API Endpoints**: 3
  - `GET /V1/products/:sku/group-prices/:customerGroupId/tiers`
  - `POST /V1/products/:sku/group-prices/:customerGroupId/tiers/:qty/price/:price`
  - `DELETE /V1/products/:sku/group-prices/:customerGroupId/tiers/:qty`

### Service: `Magento\Catalog\Api\ProductTypeListInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/ProductTypeListInterface.php`
- **Implementation File**: `vendor/magento/module-catalog/Model/ProductTypeList.php`
- **API Endpoints**: 1
  - `GET /V1/products/types`

### Service: `Magento\Catalog\Api\ProductWebsiteLinkRepositoryInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/ProductWebsiteLinkRepositoryInterface.php`
- **Implementation File**: `vendor/magento/module-catalog/Model/ProductWebsiteLinkRepository.php`
- **API Endpoints**: 3
  - `POST /V1/products/:sku/websites`
  - `PUT /V1/products/:sku/websites`
  - `DELETE /V1/products/:sku/websites/:websiteId`

### Service: `Magento\Catalog\Api\SpecialPriceStorageInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/SpecialPriceStorageInterface.php`
- **API Endpoints**: 3
  - `POST /V1/products/special-price-information`
  - `POST /V1/products/special-price`
  - `POST /V1/products/special-price-delete`

### Service: `Magento\Catalog\Api\TierPriceStorageInterface`

- **Interface File**: `vendor/magento/module-catalog/Api/TierPriceStorageInterface.php`
- **API Endpoints**: 4
  - `POST /V1/products/tier-prices-information`
  - `POST /V1/products/tier-prices`
  - `PUT /V1/products/tier-prices`
  - `POST /V1/products/tier-prices-delete`

---

## Module: `magento/module-catalog-inventory`

### Service: `Magento\CatalogInventory\Api\StockRegistryInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 4
  - `GET /V1/stockItems/:productSku`
  - `PUT /V1/products/:productSku/stockItems/:itemId`
  - `GET /V1/stockItems/lowStock/`
  - `GET /V1/stockStatuses/:productSku`

---

## Module: `magento/module-checkout`

### Service: `Magento\Checkout\Api\GuestPaymentInformationManagementInterface`

- **Interface File**: `vendor/magento/module-checkout/Api/GuestPaymentInformationManagementInterface.php`
- **Implementation File**: `vendor/magento/module-checkout/Model/GuestPaymentInformationManagement.php`
- **API Endpoints**: 3
  - `POST /V1/guest-carts/:cartId/payment-information`
  - `GET /V1/guest-carts/:cartId/payment-information`
  - `POST /V1/guest-carts/:cartId/set-payment-information`

### Service: `Magento\Checkout\Api\GuestShippingInformationManagementInterface`

- **Interface File**: `vendor/magento/module-checkout/Api/GuestShippingInformationManagementInterface.php`
- **Implementation File**: `vendor/magento/module-checkout/Model/GuestShippingInformationManagement.php`
- **API Endpoints**: 1
  - `POST /V1/guest-carts/:cartId/shipping-information`

### Service: `Magento\Checkout\Api\GuestTotalsInformationManagementInterface`

- **Interface File**: `vendor/magento/module-checkout/Api/GuestTotalsInformationManagementInterface.php`
- **Implementation File**: `vendor/magento/module-checkout/Model/GuestTotalsInformationManagement.php`
- **API Endpoints**: 1
  - `POST /V1/guest-carts/:cartId/totals-information`

### Service: `Magento\Checkout\Api\PaymentInformationManagementInterface`

- **Interface File**: `vendor/magento/module-checkout/Api/PaymentInformationManagementInterface.php`
- **Implementation File**: `vendor/magento/module-checkout/Model/PaymentInformationManagement.php`
- **API Endpoints**: 3
  - `POST /V1/carts/mine/payment-information`
  - `GET /V1/carts/mine/payment-information`
  - `POST /V1/carts/mine/set-payment-information`

### Service: `Magento\Checkout\Api\ShippingInformationManagementInterface`

- **Interface File**: `vendor/magento/module-checkout/Api/ShippingInformationManagementInterface.php`
- **Implementation File**: `vendor/magento/module-checkout/Model/ShippingInformationManagement.php`
- **API Endpoints**: 2
  - `POST /V1/carts/mine/shipping-information`
  - `POST /V1/carts/:cartId/shipping-information`

### Service: `Magento\Checkout\Api\TotalsInformationManagementInterface`

- **Interface File**: `vendor/magento/module-checkout/Api/TotalsInformationManagementInterface.php`
- **Implementation File**: `vendor/magento/module-checkout/Model/TotalsInformationManagement.php`
- **API Endpoints**: 2
  - `POST /V1/carts/:cartId/totals-information`
  - `POST /V1/carts/mine/totals-information`

---

## Module: `magento/module-checkout-agreements`

### Service: `Magento\CheckoutAgreements\Api\CheckoutAgreementsListInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `GET /V1/carts/licence/list`

### Service: `Magento\CheckoutAgreements\Api\CheckoutAgreementsRepositoryInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `GET /V1/carts/licence`

---

## Module: `magento/module-cms`

### Service: `Magento\Cms\Api\BlockRepositoryInterface`

- **Interface File**: `vendor/magento/module-cms/Api/BlockRepositoryInterface.php`
- **Implementation File**: `vendor/magento/module-cms/Model/BlockRepository.php`
- **API Endpoints**: 5
  - `GET /V1/cmsBlock/:blockId`
  - `GET /V1/cmsBlock/search`
  - `POST /V1/cmsBlock`
  - `PUT /V1/cmsBlock/:id`
  - `DELETE /V1/cmsBlock/:blockId`

### Service: `Magento\Cms\Api\PageRepositoryInterface`

- **Interface File**: `vendor/magento/module-cms/Api/PageRepositoryInterface.php`
- **Implementation File**: `vendor/magento/module-cms/Model/PageRepository.php`
- **API Endpoints**: 5
  - `GET /V1/cmsPage/:pageId`
  - `GET /V1/cmsPage/search`
  - `POST /V1/cmsPage`
  - `PUT /V1/cmsPage/:id`
  - `DELETE /V1/cmsPage/:pageId`

---

## Module: `magento/module-configurable-product`

### Service: `Magento\ConfigurableProduct\Api\ConfigurableProductManagementInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `PUT /V1/configurable-products/variation`

### Service: `Magento\ConfigurableProduct\Api\LinkManagementInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 3
  - `GET /V1/configurable-products/:sku/children`
  - `DELETE /V1/configurable-products/:sku/children/:childSku`
  - `POST /V1/configurable-products/:sku/child`

### Service: `Magento\ConfigurableProduct\Api\OptionRepositoryInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 5
  - `GET /V1/configurable-products/:sku/options/:id`
  - `GET /V1/configurable-products/:sku/options/all`
  - `POST /V1/configurable-products/:sku/options`
  - `PUT /V1/configurable-products/:sku/options/:id`
  - `DELETE /V1/configurable-products/:sku/options/:id`

---

## Module: `magento/module-customer`

### Service: `Magento\Customer\Api\AccountManagementInterface`

- **Interface File**: `vendor/magento/module-customer/Api/AccountManagementInterface.php`
- **Implementation File**: `vendor/magento/module-customer/Model/AccountManagement.php`
- **API Endpoints**: 16
  - `POST /V1/customers`
  - `PUT /V1/customers/me/activate`
  - `PUT /V1/customers/:email/activate`
  - `PUT /V1/customers/me/password`
  - `GET /V1/customers/:customerId/password/resetLinkToken/:resetPasswordLinkToken`
  - `PUT /V1/customers/password`
  - `POST /V1/customers/resetPassword`
  - `GET /V1/customers/:customerId/confirm`
  - `POST /V1/customers/confirm`
  - `PUT /V1/customers/validate`
  - `GET /V1/customers/:customerId/permissions/readonly`
  - `POST /V1/customers/isEmailAvailable`
  - `GET /V1/customers/me/billingAddress`
  - `GET /V1/customers/:customerId/billingAddress`
  - `GET /V1/customers/me/shippingAddress`
  - `GET /V1/customers/:customerId/shippingAddress`

### Service: `Magento\Customer\Api\AddressMetadataInterface`

- **Interface File**: `vendor/magento/module-customer/Api/AddressMetadataInterface.php`
- **API Endpoints**: 4
  - `GET /V1/attributeMetadata/customerAddress/attribute/:attributeCode`
  - `GET /V1/attributeMetadata/customerAddress/form/:formCode`
  - `GET /V1/attributeMetadata/customerAddress`
  - `GET /V1/attributeMetadata/customerAddress/custom`

### Service: `Magento\Customer\Api\AddressRepositoryInterface`

- **Interface File**: `vendor/magento/module-customer/Api/AddressRepositoryInterface.php`
- **API Endpoints**: 2
  - `GET /V1/customers/addresses/:addressId`
  - `DELETE /V1/addresses/:addressId`

### Service: `Magento\Customer\Api\CustomerGroupConfigInterface`

- **Interface File**: `vendor/magento/module-customer/Api/CustomerGroupConfigInterface.php`
- **Implementation File**: `vendor/magento/module-customer/Model/CustomerGroupConfig.php`
- **API Endpoints**: 1
  - `PUT /V1/customerGroups/default/:id`

### Service: `Magento\Customer\Api\CustomerMetadataInterface`

- **Interface File**: `vendor/magento/module-customer/Api/CustomerMetadataInterface.php`
- **API Endpoints**: 4
  - `GET /V1/attributeMetadata/customer/attribute/:attributeCode`
  - `GET /V1/attributeMetadata/customer/form/:formCode`
  - `GET /V1/attributeMetadata/customer`
  - `GET /V1/attributeMetadata/customer/custom`

### Service: `Magento\Customer\Api\CustomerRepositoryInterface`

- **Interface File**: `vendor/magento/module-customer/Api/CustomerRepositoryInterface.php`
- **API Endpoints**: 6
  - `GET /V1/customers/:customerId`
  - `PUT /V1/customers/:customerId`
  - `PUT /V1/customers/me`
  - `GET /V1/customers/me`
  - `GET /V1/customers/search`
  - `DELETE /V1/customers/:customerId`

### Service: `Magento\Customer\Api\GroupManagementInterface`

- **Interface File**: `vendor/magento/module-customer/Api/GroupManagementInterface.php`
- **Implementation File**: `vendor/magento/module-customer/Model/GroupManagement.php`
- **API Endpoints**: 3
  - `GET /V1/customerGroups/default/:storeId`
  - `GET /V1/customerGroups/default`
  - `GET /V1/customerGroups/:id/permissions`

### Service: `Magento\Customer\Api\GroupRepositoryInterface`

- **Interface File**: `vendor/magento/module-customer/Api/GroupRepositoryInterface.php`
- **API Endpoints**: 5
  - `GET /V1/customerGroups/:id`
  - `GET /V1/customerGroups/search`
  - `POST /V1/customerGroups`
  - `PUT /V1/customerGroups/:id`
  - `DELETE /V1/customerGroups/:id`

---

## Module: `magento/module-directory`

### Service: `Magento\Directory\Api\CountryInformationAcquirerInterface`

- **Interface File**: `vendor/magento/module-directory/Api/CountryInformationAcquirerInterface.php`
- **Implementation File**: `vendor/magento/module-directory/Model/CountryInformationAcquirer.php`
- **API Endpoints**: 2
  - `GET /V1/directory/countries`
  - `GET /V1/directory/countries/:countryId`

### Service: `Magento\Directory\Api\CurrencyInformationAcquirerInterface`

- **Interface File**: `vendor/magento/module-directory/Api/CurrencyInformationAcquirerInterface.php`
- **Implementation File**: `vendor/magento/module-directory/Model/CurrencyInformationAcquirer.php`
- **API Endpoints**: 1
  - `GET /V1/directory/currency`

---

## Module: `magento/module-downloadable`

### Service: `Magento\Downloadable\Api\LinkRepositoryInterface`

- **Interface File**: `vendor/magento/module-downloadable/Api/LinkRepositoryInterface.php`
- **Implementation File**: `vendor/magento/module-downloadable/Model/LinkRepository.php`
- **API Endpoints**: 4
  - `GET /V1/products/:sku/downloadable-links`
  - `POST /V1/products/:sku/downloadable-links`
  - `PUT /V1/products/:sku/downloadable-links/:id`
  - `DELETE /V1/products/downloadable-links/:id`

### Service: `Magento\Downloadable\Api\SampleRepositoryInterface`

- **Interface File**: `vendor/magento/module-downloadable/Api/SampleRepositoryInterface.php`
- **Implementation File**: `vendor/magento/module-downloadable/Model/SampleRepository.php`
- **API Endpoints**: 4
  - `GET /V1/products/:sku/downloadable-links/samples`
  - `POST /V1/products/:sku/downloadable-links/samples`
  - `PUT /V1/products/:sku/downloadable-links/samples/:id`
  - `DELETE /V1/products/downloadable-links/samples/:id`

---

## Module: `magento/module-eav`

### Service: `Magento\Eav\Api\AttributeSetManagementInterface`

- **Interface File**: `vendor/magento/module-eav/Api/AttributeSetManagementInterface.php`
- **Implementation File**: `vendor/magento/module-eav/Model/AttributeSetManagement.php`
- **API Endpoints**: 1
  - `POST /V1/eav/attribute-sets`

### Service: `Magento\Eav\Api\AttributeSetRepositoryInterface`

- **Interface File**: `vendor/magento/module-eav/Api/AttributeSetRepositoryInterface.php`
- **Implementation File**: `vendor/magento/module-eav/Model/AttributeSetRepository.php`
- **API Endpoints**: 4
  - `GET /V1/eav/attribute-sets/list`
  - `GET /V1/eav/attribute-sets/:attributeSetId`
  - `DELETE /V1/eav/attribute-sets/:attributeSetId`
  - `PUT /V1/eav/attribute-sets/:attributeSetId`

---

## Module: `magento/module-gift-message`

### Service: `Magento\GiftMessage\Api\CartRepositoryInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 4
  - `GET /V1/carts/:cartId/gift-message`
  - `POST /V1/carts/:cartId/gift-message`
  - `GET /V1/carts/mine/gift-message`
  - `POST /V1/carts/mine/gift-message`

### Service: `Magento\GiftMessage\Api\GuestCartRepositoryInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 2
  - `GET /V1/guest-carts/:cartId/gift-message`
  - `POST /V1/guest-carts/:cartId/gift-message`

### Service: `Magento\GiftMessage\Api\GuestItemRepositoryInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 2
  - `GET /V1/guest-carts/:cartId/gift-message/:itemId`
  - `POST /V1/guest-carts/:cartId/gift-message/:itemId`

### Service: `Magento\GiftMessage\Api\ItemRepositoryInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 4
  - `GET /V1/carts/:cartId/gift-message/:itemId`
  - `POST /V1/carts/:cartId/gift-message/:itemId`
  - `GET /V1/carts/mine/gift-message/:itemId`
  - `POST /V1/carts/mine/gift-message/:itemId`

---

## Module: `magento/module-integration`

### Service: `Magento\Integration\Api\AdminTokenServiceInterface`

- **Interface File**: `vendor/magento/module-integration/Api/AdminTokenServiceInterface.php`
- **Implementation File**: `vendor/magento/module-integration/Model/AdminTokenService.php`
- **API Endpoints**: 1
  - `POST /V1/integration/admin/token`

### Service: `Magento\Integration\Api\CustomerTokenServiceInterface`

- **Interface File**: `vendor/magento/module-integration/Api/CustomerTokenServiceInterface.php`
- **Implementation File**: `vendor/magento/module-integration/Model/CustomerTokenService.php`
- **API Endpoints**: 2
  - `POST /V1/integration/customer/token`
  - `POST /V1/integration/customer/revoke-customer-token`

---

## Module: `magento/module-inventory-api`

### Service: `Magento\InventoryApi\Api\GetSourcesAssignedToStockOrderedByPriorityInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `GET /V1/inventory/get-sources-assigned-to-stock-ordered-by-priority/:stockId`

### Service: `Magento\InventoryApi\Api\GetStockSourceLinksInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `GET /V1/inventory/stock-source-links`

### Service: `Magento\InventoryApi\Api\SourceItemRepositoryInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `GET /V1/inventory/source-items`

### Service: `Magento\InventoryApi\Api\SourceItemsDeleteInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `POST /V1/inventory/source-items-delete`

### Service: `Magento\InventoryApi\Api\SourceItemsSaveInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `POST /V1/inventory/source-items`

### Service: `Magento\InventoryApi\Api\SourceRepositoryInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 4
  - `GET /V1/inventory/sources`
  - `GET /V1/inventory/sources/:sourceCode`
  - `POST /V1/inventory/sources`
  - `PUT /V1/inventory/sources/:sourceCode`

### Service: `Magento\InventoryApi\Api\StockRepositoryInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 5
  - `GET /V1/inventory/stocks`
  - `GET /V1/inventory/stocks/:stockId`
  - `POST /V1/inventory/stocks`
  - `DELETE /V1/inventory/stocks/:stockId`
  - `PUT /V1/inventory/stocks/:stockId`

### Service: `Magento\InventoryApi\Api\StockSourceLinksDeleteInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `POST /V1/inventory/stock-source-links-delete`

### Service: `Magento\InventoryApi\Api\StockSourceLinksSaveInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `POST /V1/inventory/stock-source-links`

---

## Module: `magento/module-inventory-catalog-api`

### Service: `Magento\InventoryCatalogApi\Api\BulkInventoryTransferInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `POST /V1/inventory/bulk-product-source-transfer`

### Service: `Magento\InventoryCatalogApi\Api\BulkPartialInventoryTransferInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `POST /V1/inventory/bulk-partial-source-transfer`

### Service: `Magento\InventoryCatalogApi\Api\BulkSourceAssignInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `POST /V1/inventory/bulk-product-source-assign`

### Service: `Magento\InventoryCatalogApi\Api\BulkSourceUnassignInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `POST /V1/inventory/bulk-product-source-unassign`

---

## Module: `magento/module-inventory-distance-based-source-selection-api`

### Service: `Magento\InventoryDistanceBasedSourceSelectionApi\Api\GetDistanceInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `GET /V1/inventory/get-distance`

### Service: `Magento\InventoryDistanceBasedSourceSelectionApi\Api\GetDistanceProviderCodeInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `GET /V1/inventory/get-distance-provider-code`

### Service: `Magento\InventoryDistanceBasedSourceSelectionApi\Api\GetLatLngFromAddressInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `GET /V1/inventory/get-latlng-from-address`

### Service: `Magento\InventoryDistanceBasedSourceSelectionApi\Api\GetLatsLngsFromAddressInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `GET /V1/inventory/get-latslngs-from-address`

---

## Module: `magento/module-inventory-export-stock-api`

### Service: `Magento\InventoryExportStockApi\Api\ExportStockIndexDataInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `GET /V1/inventory/dump-stock-index-data/:salesChannelType/:salesChannelCode`

### Service: `Magento\InventoryExportStockApi\Api\ExportStockSalableQtyInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `GET /V1/inventory/export-stock-salable-qty/:salesChannelType/:salesChannelCode`

---

## Module: `magento/module-inventory-in-store-pickup-api`

### Service: `Magento\InventoryInStorePickupApi\Api\GetPickupLocationsInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `GET /V1/inventory/in-store-pickup/pickup-locations/`

---

## Module: `magento/module-inventory-in-store-pickup-sales-api`

### Service: `Magento\InventoryInStorePickupSalesApi\Api\NotifyOrdersAreReadyForPickupInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `POST /V1/order/notify-orders-are-ready-for-pickup`

---

## Module: `magento/module-inventory-low-quantity-notification-api`

### Service: `Magento\InventoryLowQuantityNotificationApi\Api\DeleteSourceItemsConfigurationInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `POST /V1/inventory/low-quantity-notifications-delete`

### Service: `Magento\InventoryLowQuantityNotificationApi\Api\GetSourceItemConfigurationInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `GET /V1/inventory/low-quantity-notification/:sourceCode/:sku`

### Service: `Magento\InventoryLowQuantityNotificationApi\Api\SourceItemConfigurationsSaveInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `POST /V1/inventory/low-quantity-notification`

---

## Module: `magento/module-inventory-sales-api`

### Service: `Magento\InventorySalesApi\Api\AreProductsSalableForRequestedQtyInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `GET /V1/inventory/are-product-salable-for-requested-qty/`

### Service: `Magento\InventorySalesApi\Api\AreProductsSalableInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `GET /V1/inventory/are-products-salable`

### Service: `Magento\InventorySalesApi\Api\GetProductSalableQtyInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `GET /V1/inventory/get-product-salable-quantity/:sku/:stockId`

### Service: `Magento\InventorySalesApi\Api\IsProductSalableForRequestedQtyInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `GET /V1/inventory/is-product-salable-for-requested-qty/:sku/:stockId/:requestedQty`

### Service: `Magento\InventorySalesApi\Api\IsProductSalableInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `GET /V1/inventory/is-product-salable/:sku/:stockId`

### Service: `Magento\InventorySalesApi\Api\StockResolverInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `GET /V1/inventory/stock-resolver/:type/:code`

---

## Module: `magento/module-inventory-source-selection-api`

### Service: `Magento\InventorySourceSelectionApi\Api\GetSourceSelectionAlgorithmListInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `GET /V1/inventory/source-selection-algorithm-list`

### Service: `Magento\InventorySourceSelectionApi\Api\SourceSelectionServiceInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `POST /V1/inventory/source-selection-algorithm-result`

---

## Module: `magento/module-quote`

### Service: `Magento\Quote\Api\BillingAddressManagementInterface`

- **Interface File**: `vendor/magento/module-quote/Api/BillingAddressManagementInterface.php`
- **Implementation File**: `vendor/magento/module-quote/Model/BillingAddressManagement.php`
- **API Endpoints**: 4
  - `GET /V1/carts/:cartId/billing-address`
  - `POST /V1/carts/:cartId/billing-address`
  - `GET /V1/carts/mine/billing-address`
  - `POST /V1/carts/mine/billing-address`

### Service: `Magento\Quote\Api\CartItemRepositoryInterface`

- **Interface File**: `vendor/magento/module-quote/Api/CartItemRepositoryInterface.php`
- **API Endpoints**: 8
  - `GET /V1/carts/:cartId/items`
  - `POST /V1/carts/:quoteId/items`
  - `PUT /V1/carts/:cartId/items/:itemId`
  - `DELETE /V1/carts/:cartId/items/:itemId`
  - `GET /V1/carts/mine/items`
  - `POST /V1/carts/mine/items`
  - `PUT /V1/carts/mine/items/:itemId`
  - `DELETE /V1/carts/mine/items/:itemId`

### Service: `Magento\Quote\Api\CartManagementInterface`

- **Interface File**: `vendor/magento/module-quote/Api/CartManagementInterface.php`
- **API Endpoints**: 7
  - `POST /V1/carts/`
  - `POST /V1/customers/:customerId/carts`
  - `PUT /V1/carts/:cartId`
  - `POST /V1/carts/mine`
  - `GET /V1/carts/mine`
  - `PUT /V1/carts/mine/order`
  - `PUT /V1/carts/:cartId/order`

### Service: `Magento\Quote\Api\CartRepositoryInterface`

- **Interface File**: `vendor/magento/module-quote/Api/CartRepositoryInterface.php`
- **API Endpoints**: 3
  - `GET /V1/carts/:cartId`
  - `GET /V1/carts/search`
  - `PUT /V1/carts/mine`

### Service: `Magento\Quote\Api\CartTotalManagementInterface`

- **Interface File**: `vendor/magento/module-quote/Api/CartTotalManagementInterface.php`
- **API Endpoints**: 1
  - `PUT /V1/carts/mine/collect-totals`

### Service: `Magento\Quote\Api\CartTotalRepositoryInterface`

- **Interface File**: `vendor/magento/module-quote/Api/CartTotalRepositoryInterface.php`
- **API Endpoints**: 2
  - `GET /V1/carts/:cartId/totals`
  - `GET /V1/carts/mine/totals`

### Service: `Magento\Quote\Api\CouponManagementInterface`

- **Interface File**: `vendor/magento/module-quote/Api/CouponManagementInterface.php`
- **Implementation File**: `vendor/magento/module-quote/Model/CouponManagement.php`
- **API Endpoints**: 6
  - `GET /V1/carts/:cartId/coupons`
  - `PUT /V1/carts/:cartId/coupons/:couponCode`
  - `DELETE /V1/carts/:cartId/coupons`
  - `GET /V1/carts/mine/coupons`
  - `PUT /V1/carts/mine/coupons/:couponCode`
  - `DELETE /V1/carts/mine/coupons`

### Service: `Magento\Quote\Api\GuestBillingAddressManagementInterface`

- **Interface File**: `vendor/magento/module-quote/Api/GuestBillingAddressManagementInterface.php`
- **API Endpoints**: 2
  - `GET /V1/guest-carts/:cartId/billing-address`
  - `POST /V1/guest-carts/:cartId/billing-address`

### Service: `Magento\Quote\Api\GuestCartItemRepositoryInterface`

- **Interface File**: `vendor/magento/module-quote/Api/GuestCartItemRepositoryInterface.php`
- **API Endpoints**: 4
  - `GET /V1/guest-carts/:cartId/items`
  - `POST /V1/guest-carts/:cartId/items`
  - `PUT /V1/guest-carts/:cartId/items/:itemId`
  - `DELETE /V1/guest-carts/:cartId/items/:itemId`

### Service: `Magento\Quote\Api\GuestCartManagementInterface`

- **Interface File**: `vendor/magento/module-quote/Api/GuestCartManagementInterface.php`
- **API Endpoints**: 3
  - `POST /V1/guest-carts`
  - `PUT /V1/guest-carts/:cartId`
  - `PUT /V1/guest-carts/:cartId/order`

### Service: `Magento\Quote\Api\GuestCartRepositoryInterface`

- **Interface File**: `vendor/magento/module-quote/Api/GuestCartRepositoryInterface.php`
- **API Endpoints**: 1
  - `GET /V1/guest-carts/:cartId`

### Service: `Magento\Quote\Api\GuestCartTotalManagementInterface`

- **Interface File**: `vendor/magento/module-quote/Api/GuestCartTotalManagementInterface.php`
- **API Endpoints**: 1
  - `PUT /V1/guest-carts/:cartId/collect-totals`

### Service: `Magento\Quote\Api\GuestCartTotalRepositoryInterface`

- **Interface File**: `vendor/magento/module-quote/Api/GuestCartTotalRepositoryInterface.php`
- **API Endpoints**: 1
  - `GET /V1/guest-carts/:cartId/totals`

### Service: `Magento\Quote\Api\GuestCouponManagementInterface`

- **Interface File**: `vendor/magento/module-quote/Api/GuestCouponManagementInterface.php`
- **API Endpoints**: 3
  - `GET /V1/guest-carts/:cartId/coupons`
  - `PUT /V1/guest-carts/:cartId/coupons/:couponCode`
  - `DELETE /V1/guest-carts/:cartId/coupons`

### Service: `Magento\Quote\Api\GuestPaymentMethodManagementInterface`

- **Interface File**: `vendor/magento/module-quote/Api/GuestPaymentMethodManagementInterface.php`
- **API Endpoints**: 3
  - `GET /V1/guest-carts/:cartId/selected-payment-method`
  - `PUT /V1/guest-carts/:cartId/selected-payment-method`
  - `GET /V1/guest-carts/:cartId/payment-methods`

### Service: `Magento\Quote\Api\GuestShipmentEstimationInterface`

- **Interface File**: `vendor/magento/module-quote/Api/GuestShipmentEstimationInterface.php`
- **API Endpoints**: 1
  - `POST /V1/guest-carts/:cartId/estimate-shipping-methods`

### Service: `Magento\Quote\Api\GuestShippingMethodManagementInterface`

- **Interface File**: `vendor/magento/module-quote/Model/GuestCart/GuestShippingMethodManagementInterface.php`
- **Implementation File**: `vendor/magento/module-quote/Model/GuestCart/GuestShippingMethodManagement.php`
- **API Endpoints**: 1
  - `GET /V1/guest-carts/:cartId/shipping-methods`

### Service: `Magento\Quote\Api\PaymentMethodManagementInterface`

- **Interface File**: `vendor/magento/module-quote/Api/PaymentMethodManagementInterface.php`
- **Implementation File**: `vendor/magento/module-quote/Model/PaymentMethodManagement.php`
- **API Endpoints**: 6
  - `GET /V1/carts/:cartId/selected-payment-method`
  - `PUT /V1/carts/:cartId/selected-payment-method`
  - `GET /V1/carts/:cartId/payment-methods`
  - `GET /V1/carts/mine/selected-payment-method`
  - `PUT /V1/carts/mine/selected-payment-method`
  - `GET /V1/carts/mine/payment-methods`

### Service: `Magento\Quote\Api\ShipmentEstimationInterface`

- **Interface File**: `vendor/magento/module-quote/Api/ShipmentEstimationInterface.php`
- **API Endpoints**: 2
  - `POST /V1/carts/:cartId/estimate-shipping-methods`
  - `POST /V1/carts/mine/estimate-shipping-methods`

### Service: `Magento\Quote\Api\ShippingMethodManagementInterface`

- **Interface File**: `vendor/magento/module-quote/Model/ShippingMethodManagementInterface.php`
- **Implementation File**: `vendor/magento/module-quote/Model/ShippingMethodManagement.php`
- **API Endpoints**: 4
  - `GET /V1/carts/:cartId/shipping-methods`
  - `POST /V1/carts/:cartId/estimate-shipping-methods-by-address-id`
  - `GET /V1/carts/mine/shipping-methods`
  - `POST /V1/carts/mine/estimate-shipping-methods-by-address-id`

---

## Module: `magento/module-sales`

### Service: `Magento\Sales\Api\CreditmemoCommentRepositoryInterface`

- **Interface File**: `vendor/magento/module-sales/Api/CreditmemoCommentRepositoryInterface.php`
- **API Endpoints**: 1
  - `POST /V1/creditmemo/:id/comments`

### Service: `Magento\Sales\Api\CreditmemoManagementInterface`

- **Interface File**: `vendor/magento/module-sales/Api/CreditmemoManagementInterface.php`
- **API Endpoints**: 4
  - `GET /V1/creditmemo/:id/comments`
  - `PUT /V1/creditmemo/:id`
  - `POST /V1/creditmemo/:id/emails`
  - `POST /V1/creditmemo/refund`

### Service: `Magento\Sales\Api\CreditmemoRepositoryInterface`

- **Interface File**: `vendor/magento/module-sales/Api/CreditmemoRepositoryInterface.php`
- **API Endpoints**: 3
  - `GET /V1/creditmemos`
  - `GET /V1/creditmemo/:id`
  - `POST /V1/creditmemo`

### Service: `Magento\Sales\Api\InvoiceCommentRepositoryInterface`

- **Interface File**: `vendor/magento/module-sales/Api/InvoiceCommentRepositoryInterface.php`
- **API Endpoints**: 1
  - `POST /V1/invoices/comments`

### Service: `Magento\Sales\Api\InvoiceManagementInterface`

- **Interface File**: `vendor/magento/module-sales/Api/InvoiceManagementInterface.php`
- **API Endpoints**: 4
  - `GET /V1/invoices/:id/comments`
  - `POST /V1/invoices/:id/emails`
  - `POST /V1/invoices/:id/void`
  - `POST /V1/invoices/:id/capture`

### Service: `Magento\Sales\Api\InvoiceOrderInterface`

- **Interface File**: `vendor/magento/module-sales/Model/Order/Validation/InvoiceOrderInterface.php`
- **Implementation File**: `vendor/magento/module-sales/Model/Order/Validation/InvoiceOrder.php`
- **API Endpoints**: 1
  - `POST /V1/order/:orderId/invoice`

### Service: `Magento\Sales\Api\InvoiceRepositoryInterface`

- **Interface File**: `vendor/magento/module-sales/Api/InvoiceRepositoryInterface.php`
- **API Endpoints**: 3
  - `GET /V1/invoices/:id`
  - `GET /V1/invoices`
  - `POST /V1/invoices/`

### Service: `Magento\Sales\Api\OrderAddressRepositoryInterface`

- **Interface File**: `vendor/magento/module-sales/Api/OrderAddressRepositoryInterface.php`
- **API Endpoints**: 1
  - `PUT /V1/orders/:parent_id`

### Service: `Magento\Sales\Api\OrderItemRepositoryInterface`

- **Interface File**: `vendor/magento/module-sales/Api/OrderItemRepositoryInterface.php`
- **API Endpoints**: 2
  - `GET /V1/orders/items/:id`
  - `GET /V1/orders/items`

### Service: `Magento\Sales\Api\OrderManagementInterface`

- **Interface File**: `vendor/magento/module-sales/Api/OrderManagementInterface.php`
- **API Endpoints**: 7
  - `GET /V1/orders/:id/statuses`
  - `POST /V1/orders/:id/cancel`
  - `POST /V1/orders/:id/emails`
  - `POST /V1/orders/:id/hold`
  - `POST /V1/orders/:id/unhold`
  - `POST /V1/orders/:id/comments`
  - `GET /V1/orders/:id/comments`

### Service: `Magento\Sales\Api\OrderRepositoryInterface`

- **Interface File**: `vendor/magento/module-sales/Api/OrderRepositoryInterface.php`
- **Implementation File**: `vendor/magento/module-sales/Model/OrderRepository.php`
- **API Endpoints**: 4
  - `GET /V1/orders/:id`
  - `GET /V1/orders`
  - `PUT /V1/orders/create`
  - `POST /V1/orders`

### Service: `Magento\Sales\Api\RefundInvoiceInterface`

- **Interface File**: `vendor/magento/module-sales/Model/Order/Validation/RefundInvoiceInterface.php`
- **Implementation File**: `vendor/magento/module-sales/Model/Order/Validation/RefundInvoice.php`
- **API Endpoints**: 1
  - `POST /V1/invoice/:invoiceId/refund`

### Service: `Magento\Sales\Api\RefundOrderInterface`

- **Interface File**: `vendor/magento/module-sales/Model/Order/Validation/RefundOrderInterface.php`
- **Implementation File**: `vendor/magento/module-sales/Model/Order/Validation/RefundOrder.php`
- **API Endpoints**: 1
  - `POST /V1/order/:orderId/refund`

### Service: `Magento\Sales\Api\ShipOrderInterface`

- **Interface File**: `vendor/magento/module-sales/Model/Order/Validation/ShipOrderInterface.php`
- **Implementation File**: `vendor/magento/module-sales/Model/Order/Validation/ShipOrder.php`
- **API Endpoints**: 1
  - `POST /V1/order/:orderId/ship`

### Service: `Magento\Sales\Api\ShipmentCommentRepositoryInterface`

- **Interface File**: `vendor/magento/module-sales/Api/ShipmentCommentRepositoryInterface.php`
- **API Endpoints**: 1
  - `POST /V1/shipment/:id/comments`

### Service: `Magento\Sales\Api\ShipmentManagementInterface`

- **Interface File**: `vendor/magento/module-sales/Api/ShipmentManagementInterface.php`
- **API Endpoints**: 3
  - `GET /V1/shipment/:id/comments`
  - `POST /V1/shipment/:id/emails`
  - `GET /V1/shipment/:id/label`

### Service: `Magento\Sales\Api\ShipmentRepositoryInterface`

- **Interface File**: `vendor/magento/module-sales/Api/ShipmentRepositoryInterface.php`
- **API Endpoints**: 3
  - `GET /V1/shipment/:id`
  - `GET /V1/shipments`
  - `POST /V1/shipment/`

### Service: `Magento\Sales\Api\ShipmentTrackRepositoryInterface`

- **Interface File**: `vendor/magento/module-sales/Api/ShipmentTrackRepositoryInterface.php`
- **API Endpoints**: 2
  - `POST /V1/shipment/track`
  - `DELETE /V1/shipment/track/:id`

### Service: `Magento\Sales\Api\TransactionRepositoryInterface`

- **Interface File**: `vendor/magento/module-sales/Api/TransactionRepositoryInterface.php`
- **API Endpoints**: 2
  - `GET /V1/transactions/:id`
  - `GET /V1/transactions`

---

## Module: `magento/module-sales-rule`

### Service: `Magento\SalesRule\Api\CouponManagementInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 3
  - `POST /V1/coupons/generate`
  - `POST /V1/coupons/deleteByIds`
  - `POST /V1/coupons/deleteByCodes`

### Service: `Magento\SalesRule\Api\CouponRepositoryInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 5
  - `GET /V1/coupons/:couponId`
  - `GET /V1/coupons/search`
  - `POST /V1/coupons`
  - `PUT /V1/coupons/:couponId`
  - `DELETE /V1/coupons/:couponId`

### Service: `Magento\SalesRule\Api\RuleRepositoryInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 5
  - `GET /V1/salesRules/:ruleId`
  - `GET /V1/salesRules/search`
  - `POST /V1/salesRules`
  - `PUT /V1/salesRules/:ruleId`
  - `DELETE /V1/salesRules/:ruleId`

---

## Module: `magento/module-search`

### Service: `Magento\Search\Api\SearchInterface`

- **Interface File**: `vendor/magento/module-search/Api/SearchInterface.php`
- **Implementation File**: `vendor/magento/module-search/Model/Search.php`
- **API Endpoints**: 1
  - `GET /V1/search`

---

## Module: `magento/module-store`

### Service: `Magento\Store\Api\GroupRepositoryInterface`

- **Interface File**: `vendor/magento/module-store/Api/GroupRepositoryInterface.php`
- **Implementation File**: `vendor/magento/module-store/Model/GroupRepository.php`
- **API Endpoints**: 1
  - `GET /V1/store/storeGroups`

### Service: `Magento\Store\Api\StoreConfigManagerInterface`

- **Interface File**: `vendor/magento/module-store/Api/StoreConfigManagerInterface.php`
- **API Endpoints**: 1
  - `GET /V1/store/storeConfigs`

### Service: `Magento\Store\Api\StoreRepositoryInterface`

- **Interface File**: `vendor/magento/module-store/Api/StoreRepositoryInterface.php`
- **Implementation File**: `vendor/magento/module-store/Model/StoreRepository.php`
- **API Endpoints**: 1
  - `GET /V1/store/storeViews`

### Service: `Magento\Store\Api\WebsiteRepositoryInterface`

- **Interface File**: `vendor/magento/module-store/Api/WebsiteRepositoryInterface.php`
- **Implementation File**: `vendor/magento/module-store/Model/WebsiteRepository.php`
- **API Endpoints**: 1
  - `GET /V1/store/websites`

---

## Module: `magento/module-tax`

### Service: `Magento\Tax\Api\TaxClassRepositoryInterface`

- **Interface File**: `vendor/magento/module-tax/Api/TaxClassRepositoryInterface.php`
- **API Endpoints**: 5
  - `POST /V1/taxClasses`
  - `GET /V1/taxClasses/:taxClassId`
  - `PUT /V1/taxClasses/:classId`
  - `DELETE /V1/taxClasses/:taxClassId`
  - `GET /V1/taxClasses/search`

### Service: `Magento\Tax\Api\TaxRateRepositoryInterface`

- **Interface File**: `vendor/magento/module-tax/Api/TaxRateRepositoryInterface.php`
- **API Endpoints**: 5
  - `POST /V1/taxRates`
  - `GET /V1/taxRates/:rateId`
  - `PUT /V1/taxRates`
  - `DELETE /V1/taxRates/:rateId`
  - `GET /V1/taxRates/search`

### Service: `Magento\Tax\Api\TaxRuleRepositoryInterface`

- **Interface File**: `vendor/magento/module-tax/Api/TaxRuleRepositoryInterface.php`
- **Implementation File**: `vendor/magento/module-tax/Model/TaxRuleRepository.php`
- **API Endpoints**: 5
  - `POST /V1/taxRules`
  - `PUT /V1/taxRules`
  - `DELETE /V1/taxRules/:ruleId`
  - `GET /V1/taxRules/:ruleId`
  - `GET /V1/taxRules/search`

---

## Module: `magento/module-two-factor-auth`

### Service: `Magento\TwoFactorAuth\Api\AdminTokenServiceInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `POST /V1/integration/admin/token`

### Service: `Magento\TwoFactorAuth\Api\AuthyAuthenticateInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 3
  - `POST /V1/tfa/provider/authy/authenticate`
  - `POST /V1/tfa/provider/authy/send-token/:via`
  - `POST /V1/tfa/provider/authy/authenticate-onetouch`

### Service: `Magento\TwoFactorAuth\Api\AuthyConfigureInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 2
  - `POST /V1/tfa/provider/authy/configure`
  - `POST /V1/tfa/provider/authy/activate`

### Service: `Magento\TwoFactorAuth\Api\DuoAuthenticateInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 2
  - `POST /V1/tfa/provider/duo_security/get-authentication-data`
  - `POST /V1/tfa/provider/duo_security/authenticate`

### Service: `Magento\TwoFactorAuth\Api\DuoConfigureInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 2
  - `POST /V1/tfa/provider/duo_security/configure`
  - `POST /V1/tfa/provider/duo_security/activate`

### Service: `Magento\TwoFactorAuth\Api\GoogleAuthenticateInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `POST /V1/tfa/provider/google/authenticate`

### Service: `Magento\TwoFactorAuth\Api\GoogleConfigureInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 2
  - `POST /V1/tfa/provider/google/configure`
  - `POST /V1/tfa/provider/google/activate`

### Service: `Magento\TwoFactorAuth\Api\TfaInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 6
  - `GET /V1/tfa/installed-providers`
  - `GET /V1/tfa/forced-providers`
  - `GET /V1/tfa/user-providers/:userId`
  - `GET /V1/tfa/providers-to-activate/:userId`
  - `PUT /V1/tfa/default-provider-code/:userId`
  - `PUT /V1/tfa/user-providers/:userId`

### Service: `Magento\TwoFactorAuth\Api\TfatActionsInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 2
  - `GET /V1/tfa/tfat-user-providers`
  - `GET /V1/tfa/tfat-providers-to-activate`

### Service: `Magento\TwoFactorAuth\Api\U2fKeyAuthenticateInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 2
  - `POST /V1/tfa/provider/u2fkey/authentication-challenge`
  - `POST /V1/tfa/provider/u2fkey/verify`

### Service: `Magento\TwoFactorAuth\Api\U2fKeyConfigureInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 2
  - `POST /V1/tfa/provider/u2fkey/configure`
  - `POST /V1/tfa/provider/u2fkey/activate`

### Service: `Magento\TwoFactorAuth\Api\UserConfigManagerInterface`

- **Interface File**: *Not found*
- **API Endpoints**: 1
  - `GET /V1/tfa/default-provider-code/:userId`

---

## Module: `paypal/module-braintree-core`

### Service: `PayPal\Braintree\Api\AuthInterface`

- **Interface File**: `vendor/paypal/module-braintree-core/Api/AuthInterface.php`
- **API Endpoints**: 1
  - `GET /V1/applepay/auth`

---
