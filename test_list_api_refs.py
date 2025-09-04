#!/usr/bin/env python3
"""
Test script for the modified list_api_refs tool behavior
"""

import sys
import os
sys.path.append(os.path.dirname(__file__))

from server import search_best_api_refs

def test_search_function():
    """Test the search_best_api_refs function with a simple keyword."""
    print("Testing search_best_api_refs function...")
    print("=" * 50)

    # Test with a common keyword that should appear in multiple API files
    keyword = "button"
    limit = 3

    print(f"Searching for keyword: '{keyword}' with limit: {limit}")
    print("-" * 30)

    try:
        results = search_best_api_refs(keyword, limit)

        print(f"Found {len(results)} results:")
        print()

        for i, result in enumerate(results, 1):
            print(f"Result {i}:")
            print(f"  URI: {result['resource']['uri']}")
            print(f"  Score: {result['resource']['score']}")
            print(f"  Content preview: {result['resource']['text'][:200]}...")
            print()

        if not results:
            print("No results found for the keyword")
            return False

        # Verify scoring logic
        for result in results:
            score = result['resource']['score']
            if score < 1 or score > 100:  # Reasonable boundaries
                print(f"Warning: Unusual score {score} for {result['resource']['uri']}")
                return False

        print("✅ Test passed - search function works correctly")
        return True

    except Exception as e:
        print(f"❌ Test failed with error: {e}")
        return False

if __name__ == "__main__":
    success = test_search_function()
    sys.exit(0 if success else 1)
