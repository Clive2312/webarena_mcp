#!/usr/bin/env python3
"""
Generate README.md documentation from parsed API definitions
"""

import json
from collections import defaultdict

def load_api_definitions():
    """Load the parsed API definitions"""
    with open('/home/clive/code/webarena_mcp/envs/shopping/api_definitions.json', 'r') as f:
        return json.load(f)

def group_apis_by_category(apis):
    """Group APIs by functional category"""
    categories = defaultdict(list)

    for api in apis:
        url = api['url']
        module = api['module']

        # Categorize by URL pattern or module
        if '/products' in url or 'catalog' in module:
            category = 'Products & Catalog'
        elif '/customers' in url or 'customer' in module:
            category = 'Customers'
        elif '/carts' in url or '/quotes' in url or 'quote' in module:
            category = 'Shopping Cart'
        elif '/orders' in url or 'sales' in module:
            category = 'Orders & Sales'
        elif '/categories' in url:
            category = 'Categories'
        elif '/reviews' in url:
            category = 'Reviews'
        elif '/invoices' in url or '/shipments' in url or '/creditmemos' in url:
            category = 'Order Management'
        elif '/checkout' in url or 'checkout' in module:
            category = 'Checkout'
        elif '/countries' in url or '/store' in url or 'directory' in module or 'store' in module:
            category = 'Store & Configuration'
        elif '/inventory' in url or 'inventory' in module:
            category = 'Inventory'
        elif '/cms' in url or 'cms' in module:
            category = 'CMS'
        elif '/tax' in url or 'tax' in module:
            category = 'Tax'
        elif '/gift-message' in url or 'gift' in module:
            category = 'Gift Messages'
        elif '/sales-rules' in url or '/coupons' in url or 'sales-rule' in module:
            category = 'Promotions & Coupons'
        elif '/integration' in url or 'integration' in module:
            category = 'Integration'
        elif '/two-factor-auth' in url or 'two-factor-auth' in module:
            category = 'Authentication'
        elif '/bulk' in url:
            category = 'Bulk Operations'
        elif '/search' in url or 'search' in module:
            category = 'Search'
        elif '/configurable-products' in url or 'configurable' in module:
            category = 'Configurable Products'
        elif '/bundle' in url or 'bundle' in module:
            category = 'Bundle Products'
        elif '/downloadable' in url or 'downloadable' in module:
            category = 'Downloadable Products'
        elif '/eav' in url or 'eav' in module:
            category = 'EAV Attributes'
        else:
            category = 'Other'

        categories[category].append(api)

    return dict(categories)

def generate_markdown(data):
    """Generate the README.md content"""

    md = []
    md.append("# WebArena Magento 2 REST API Documentation\n")
    md.append("This document catalogs all REST API endpoints defined in the WebArena shopping website.\n")
    md.append(f"**Base URL**: `http://ec2-18-218-205-96.us-east-2.compute.amazonaws.com:8082/rest/`\n")
    md.append(f"**Total APIs**: {data['total_apis']}")
    md.append(f"**Total Modules**: {data['total_modules']}\n")
    md.append("---\n")

    md.append("## Table of Contents\n")

    # Group APIs by category
    categories = group_apis_by_category(data['apis'])

    # Generate TOC
    for i, category in enumerate(sorted(categories.keys()), 1):
        md.append(f"{i}. [{category}](#{category.lower().replace(' ', '-').replace('&', '')})")

    md.append("\n---\n")

    # Generate detailed sections
    for category in sorted(categories.keys()):
        apis = categories[category]
        md.append(f"## {category}\n")
        md.append(f"**Total Endpoints**: {len(apis)}\n")

        # Group by module within category
        by_module = defaultdict(list)
        for api in apis:
            by_module[api['module']].append(api)

        for module in sorted(by_module.keys()):
            module_apis = by_module[module]
            md.append(f"### Module: `{module}`\n")

            for api in module_apis:
                method = api['method']
                url = api['url']
                service_class = api['service_class']
                service_method = api['service_method']
                resources = ', '.join(api['resources']) if api['resources'] else 'None'
                webapi_file = api['webapi_file']

                md.append(f"#### `{method} {url}`\n")
                md.append(f"- **Service Class**: `{service_class}`")
                md.append(f"- **Service Method**: `{service_method}`")
                md.append(f"- **Required Resources**: `{resources}`")
                md.append(f"- **Definition File**: `{webapi_file}`\n")

        md.append("---\n")

    # Add module summary
    md.append("## Module Summary\n")
    md.append("| Module | API Count |")
    md.append("|--------|-----------|")

    module_counts = defaultdict(int)
    for api in data['apis']:
        module_counts[api['module']] += 1

    for module, count in sorted(module_counts.items(), key=lambda x: x[1], reverse=True):
        md.append(f"| `{module}` | {count} |")

    md.append("\n---\n")

    # Add implementation notes
    md.append("## Implementation Notes\n")
    md.append("### Magento 2 REST API Structure\n")
    md.append("The REST APIs are defined in `webapi.xml` files within each Magento module. Each API route maps to:\n")
    md.append("- **Service Interface**: A PHP interface that defines the contract")
    md.append("- **Service Implementation**: A PHP class that implements the interface")
    md.append("- **Resources**: ACL (Access Control List) resources that define permissions\n")

    md.append("### Authentication\n")
    md.append("Most APIs require authentication tokens:\n")
    md.append("- **Customer Token**: For customer-facing operations (obtained via `/V1/integration/customer/token`)")
    md.append("- **Admin Token**: For administrative operations (obtained via `/V1/integration/admin/token`)")
    md.append("- **Anonymous**: Some APIs are accessible without authentication\n")

    md.append("### Common API Patterns\n")
    md.append("- `GET /V1/resource` - List resources")
    md.append("- `GET /V1/resource/:id` - Get a specific resource")
    md.append("- `POST /V1/resource` - Create a new resource")
    md.append("- `PUT /V1/resource/:id` - Update a resource")
    md.append("- `DELETE /V1/resource/:id` - Delete a resource\n")

    md.append("### API Versioning\n")
    md.append("All APIs are under the `/V1/` namespace. Magento uses this versioning scheme to maintain backward compatibility.\n")

    md.append("---\n")
    md.append("*Generated automatically from webapi.xml definitions*\n")

    return '\n'.join(md)

def main():
    """Main function"""
    print("Loading API definitions...")
    data = load_api_definitions()

    print("Generating README.md...")
    markdown = generate_markdown(data)

    output_file = '/home/clive/code/webarena_mcp/envs/shopping/merged/README.md'
    with open(output_file, 'w') as f:
        f.write(markdown)

    print(f"\nREADME.md generated successfully!")
    print(f"Location: {output_file}")
    print(f"\nSummary:")
    print(f"  - Total APIs: {data['total_apis']}")
    print(f"  - Total Modules: {data['total_modules']}")

    # Print category breakdown
    categories = group_apis_by_category(data['apis'])
    print(f"  - Categories: {len(categories)}")
    print(f"\nTop Categories:")
    for category, apis in sorted(categories.items(), key=lambda x: len(x[1]), reverse=True)[:10]:
        print(f"    - {category}: {len(apis)} APIs")

if __name__ == '__main__':
    main()
