#!/usr/bin/env python
"""Test script to verify hooks are working"""
import sys
sys.path.insert(0, '.')
from environment import before_all, before_scenario

class MockContext:
    pass

class MockScenario:
    name = "Test Scenario"

ctx = MockContext()
try:
    before_all(ctx)
    print('[OK] before_all succeeded')
    print(f'[OK] browser exists: {hasattr(ctx, "browser")}')
except Exception as e:
    print(f'[ERROR] before_all failed: {e}')
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test before_scenario
try:
    before_scenario(ctx, MockScenario())
    print('[OK] before_scenario succeeded')
    print(f'[OK] page exists: {hasattr(ctx, "page")}')
    print(f'[OK] base_url: {ctx.base_url}')
except Exception as e:
    print(f'[ERROR] before_scenario failed: {e}')
    import traceback
    traceback.print_exc()
    sys.exit(1)

print('\n[SUCCESS] All hooks working correctly!')

