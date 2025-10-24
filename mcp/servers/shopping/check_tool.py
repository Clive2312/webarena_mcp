#!/usr/bin/env python3
from fastmcp import FastMCP

mcp = FastMCP('test')

@mcp.tool()
async def test_fn():
    return 'hello'

print(f"Type: {type(test_fn)}")
print(f"Attributes: {dir(test_fn)}")

# Check if it has a fn or func attribute
if hasattr(test_fn, 'fn'):
    print(f"Has 'fn' attribute: {test_fn.fn}")
if hasattr(test_fn, 'func'):
    print(f"Has 'func' attribute: {test_fn.func}")
if hasattr(test_fn, '_fn'):
    print(f"Has '_fn' attribute: {test_fn._fn}")
if hasattr(test_fn, '__wrapped__'):
    print(f"Has '__wrapped__' attribute: {test_fn.__wrapped__}")
