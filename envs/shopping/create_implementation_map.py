#!/usr/bin/env python3
"""
Create a mapping of API service classes to their implementation files
"""

import json
import os
import glob
from pathlib import Path

BASE_PATH = "/home/clive/code/webarena_mcp/envs/shopping/merged/var/www/magento2"

def find_interface_file(service_class, base_path):
    """Find the PHP interface file for a service class"""
    if not service_class:
        return None

    # Convert namespace to file path
    # Example: Magento\Catalog\Api\ProductRepositoryInterface -> Magento/Catalog/Api/ProductRepositoryInterface.php
    interface_path = service_class.replace('\\', '/')

    # Try different base paths
    search_patterns = [
        f"vendor/{interface_path}.php",
        f"app/code/{interface_path}.php",
    ]

    for pattern in search_patterns:
        full_pattern = os.path.join(base_path, pattern)
        matches = glob.glob(full_pattern, recursive=False)
        if matches:
            return os.path.relpath(matches[0], base_path)

    # Try searching within module directories
    # Extract vendor and package from service class
    parts = service_class.split('\\')
    if len(parts) >= 3:
        vendor = parts[0].lower()
        package = parts[1]

        # Try common patterns
        patterns = [
            f"vendor/{vendor.lower()}/module-{package.lower()}*/**/{interface_path.split('/')[-1]}.php",
            f"vendor/{vendor.lower()}/{package.lower()}*/**/{interface_path.split('/')[-1]}.php",
        ]

        for pattern in patterns:
            full_pattern = os.path.join(base_path, pattern)
            matches = glob.glob(full_pattern, recursive=True)
            if matches:
                return os.path.relpath(matches[0], base_path)

    return None

def find_implementation_file(interface_file, base_path):
    """Find the implementation file for an interface"""
    if not interface_file:
        return None

    # Common pattern: Interface ends with 'Interface', implementation doesn't
    if 'Interface.php' in interface_file:
        impl_file = interface_file.replace('Interface.php', '.php')
        full_path = os.path.join(base_path, impl_file)
        if os.path.exists(full_path):
            return impl_file

        # Try looking in Model directory
        impl_file = interface_file.replace('/Api/', '/Model/').replace('Interface.php', '.php')
        full_path = os.path.join(base_path, impl_file)
        if os.path.exists(full_path):
            return impl_file

    # Try to find by searching di.xml preferences
    return None

def load_api_definitions():
    """Load the parsed API definitions"""
    with open('/home/clive/code/webarena_mcp/envs/shopping/api_definitions.json', 'r') as f:
        return json.load(f)

def main():
    """Main function"""
    print("Loading API definitions...")
    data = load_api_definitions()

    print("Finding implementation files...")

    # Track unique service classes
    service_classes = {}
    for api in data['apis']:
        service_class = api['service_class']
        if service_class not in service_classes:
            service_classes[service_class] = {
                'interface_file': None,
                'implementation_file': None,
                'apis': []
            }
        service_classes[service_class]['apis'].append(api)

    # Find interface files
    total = len(service_classes)
    found = 0
    for i, (service_class, info) in enumerate(service_classes.items(), 1):
        if i % 10 == 0:
            print(f"  Processing {i}/{total}...")

        interface_file = find_interface_file(service_class, BASE_PATH)
        if interface_file:
            info['interface_file'] = interface_file
            found += 1

            # Try to find implementation
            impl_file = find_implementation_file(interface_file, BASE_PATH)
            if impl_file:
                info['implementation_file'] = impl_file

    print(f"Found interface files for {found}/{total} service classes")

    # Generate markdown
    md = []
    md.append("# API Implementation File Mapping\n")
    md.append("This document maps REST API endpoints to their PHP implementation files.\n")
    md.append(f"**Total Service Classes**: {len(service_classes)}\n")
    md.append(f"**Found Interface Files**: {found}\n")
    md.append("---\n")

    # Group by module
    from collections import defaultdict
    by_module = defaultdict(list)

    for service_class, info in service_classes.items():
        if info['apis']:
            module = info['apis'][0]['module']
            by_module[module].append((service_class, info))

    for module in sorted(by_module.keys()):
        md.append(f"## Module: `{module}`\n")

        for service_class, info in sorted(by_module[module]):
            md.append(f"### Service: `{service_class}`\n")

            if info['interface_file']:
                md.append(f"- **Interface File**: `{info['interface_file']}`")
            else:
                md.append(f"- **Interface File**: *Not found*")

            if info['implementation_file']:
                md.append(f"- **Implementation File**: `{info['implementation_file']}`")

            md.append(f"- **API Endpoints**: {len(info['apis'])}")

            # List APIs
            for api in info['apis']:
                md.append(f"  - `{api['method']} {api['url']}`")

            md.append("")

        md.append("---\n")

    # Write to file
    output_file = '/home/clive/code/webarena_mcp/envs/shopping/merged/API_IMPLEMENTATION_MAP.md'
    with open(output_file, 'w') as f:
        f.write('\n'.join(md))

    print(f"\nImplementation mapping saved to: {output_file}")

    # Also save as JSON
    json_output = {
        'service_classes': service_classes,
        'total': len(service_classes),
        'found': found
    }

    json_file = '/home/clive/code/webarena_mcp/envs/shopping/implementation_map.json'
    with open(json_file, 'w') as f:
        json.dump(json_output, f, indent=2)

    print(f"JSON mapping saved to: {json_file}")

if __name__ == '__main__':
    main()
