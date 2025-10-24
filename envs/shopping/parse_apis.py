#!/usr/bin/env python3
"""
Parse Magento 2 webapi.xml files to extract REST API definitions
"""

import os
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import defaultdict
import json

BASE_PATH = "/home/clive/code/webarena_mcp/envs/shopping/merged/var/www/magento2"

def parse_webapi_xml(file_path):
    """Parse a webapi.xml file and extract API routes"""
    apis = []

    try:
        tree = ET.parse(file_path)
        root = tree.getroot()

        # Find all route definitions
        for route in root.findall('.//route'):
            url = route.get('url')
            method = route.get('method')

            # Find service class and method
            service = route.find('service')
            if service is not None:
                service_class = service.get('class')
                service_method = service.get('method')

                # Find resources (permissions)
                resources = route.find('resources')
                resource_list = []
                if resources is not None:
                    for resource in resources.findall('resource'):
                        resource_ref = resource.get('ref')
                        if resource_ref:
                            resource_list.append(resource_ref)

                apis.append({
                    'url': url,
                    'method': method,
                    'service_class': service_class,
                    'service_method': service_method,
                    'resources': resource_list,
                    'file': file_path
                })

    except Exception as e:
        print(f"Error parsing {file_path}: {e}")

    return apis

def find_service_implementation(service_class, base_path):
    """Find the PHP file that implements the service interface"""
    # Convert namespace to file path
    # Example: Magento\Catalog\Api\ProductRepositoryInterface -> Magento/Catalog/Api/ProductRepositoryInterface.php

    if not service_class:
        return None

    # Try to find the interface file
    interface_path = service_class.replace('\\', '/')

    # Search in vendor directory
    search_paths = [
        f"vendor/{interface_path}.php",
        f"vendor/magento/*/{interface_path}.php",
        f"app/code/{interface_path}.php"
    ]

    for pattern in search_paths:
        full_pattern = os.path.join(base_path, pattern)
        import glob
        matches = glob.glob(full_pattern)
        if matches:
            return matches[0]

    return None

def main():
    """Main function to parse all webapi.xml files"""

    # Find all webapi.xml files (excluding test files)
    webapi_files = []
    for root, dirs, files in os.walk(BASE_PATH):
        # Skip test directories
        if '/dev/tests/' in root or '/Test/' in root:
            continue

        for file in files:
            if file == 'webapi.xml':
                webapi_files.append(os.path.join(root, file))

    print(f"Found {len(webapi_files)} webapi.xml files")

    # Parse all files and collect APIs
    all_apis = []
    api_by_module = defaultdict(list)

    for webapi_file in webapi_files:
        apis = parse_webapi_xml(webapi_file)

        # Extract module name from path
        rel_path = os.path.relpath(webapi_file, BASE_PATH)
        if 'vendor/magento/module-' in rel_path:
            module = rel_path.split('vendor/magento/module-')[1].split('/')[0]
            module = f"magento/module-{module}"
        elif 'vendor/' in rel_path:
            parts = rel_path.split('vendor/')[1].split('/')
            if len(parts) >= 2:
                module = f"{parts[0]}/{parts[1]}"
            else:
                module = "unknown"
        else:
            module = "custom"

        for api in apis:
            api['module'] = module
            api['webapi_file'] = os.path.relpath(webapi_file, BASE_PATH)
            all_apis.append(api)
            api_by_module[module].append(api)

    print(f"Total APIs found: {len(all_apis)}")
    print(f"Modules: {len(api_by_module)}")

    # Save to JSON for further processing
    output = {
        'total_apis': len(all_apis),
        'total_modules': len(api_by_module),
        'apis': all_apis,
        'by_module': dict(api_by_module)
    }

    output_file = '/home/clive/code/webarena_mcp/envs/shopping/api_definitions.json'
    with open(output_file, 'w') as f:
        json.dump(output, f, indent=2)

    print(f"\nAPI definitions saved to: {output_file}")

    # Print summary by module
    print("\n=== API Count by Module ===")
    for module, apis in sorted(api_by_module.items(), key=lambda x: len(x[1]), reverse=True):
        print(f"{module}: {len(apis)} APIs")

if __name__ == '__main__':
    main()
