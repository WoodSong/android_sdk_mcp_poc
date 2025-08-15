#!/usr/bin/env python3
"""
Test script for SAP Fiori MCP Server functionality
"""

import asyncio
import sys
from pathlib import Path

# Add the server directory to the path
sys.path.insert(0, str(Path(__file__).parent))

from server import (
    find_markdown_files,
    read_file_content,
    search_in_files,
    validate_path,
    API_REF_DIR,
    FEATURE_GUIDES_DIR,
    BASE_DIR
)

async def test_list_api_refs():
    """Test listing API reference files."""
    print("Testing list_api_refs...")
    files = find_markdown_files(API_REF_DIR)
    print(f"Found {len(files)} API reference files")
    if files:
        print("Sample files:")
        for file in files[:5]:  # Show first 5
            print(f"  - {file}")
    return len(files) > 0

async def test_list_feature_guides():
    """Test listing feature guide files."""
    print("\nTesting list_feature_guides...")
    files = find_markdown_files(FEATURE_GUIDES_DIR)
    print(f"Found {len(files)} feature guide files")
    if files:
        print("Sample files:")
        for file in files[:5]:  # Show first 5
            print(f"  - {file}")
    return len(files) > 0

async def test_get_api_ref():
    """Test reading an API reference file."""
    print("\nTesting get_api_ref...")
    files = find_markdown_files(API_REF_DIR)
    if not files:
        print("No API reference files found to test")
        return False
    
    # Test with the first file
    test_file = files[0]
    file_path = BASE_DIR / test_file
    
    if not validate_path(file_path, API_REF_DIR):
        print(f"Path validation failed for {test_file}")
        return False
    
    try:
        content = read_file_content(file_path)
        print(f"Successfully read {test_file} ({len(content)} characters)")
        print(f"First 200 characters: {content[:200]}...")
        return True
    except Exception as e:
        print(f"Failed to read {test_file}: {e}")
        return False

async def test_get_feature_guide():
    """Test reading a feature guide file."""
    print("\nTesting get_feature_guide...")
    files = find_markdown_files(FEATURE_GUIDES_DIR)
    if not files:
        print("No feature guide files found to test")
        return False
    
    # Test with the first file
    test_file = files[0]
    file_path = BASE_DIR / test_file
    
    if not validate_path(file_path, FEATURE_GUIDES_DIR):
        print(f"Path validation failed for {test_file}")
        return False
    
    try:
        content = read_file_content(file_path)
        print(f"Successfully read {test_file} ({len(content)} characters)")
        print(f"First 200 characters: {content[:200]}...")
        return True
    except Exception as e:
        print(f"Failed to read {test_file}: {e}")
        return False

async def test_get_api_ref_by_artifact():
    """Test getting an API reference by artifact name."""
    print("\nTesting get_api_ref_by_artifact...")

    # Test with a valid artifact
    artifact_name = "com.sap.cloud.mobile.fiori.compose.appbar.model"
    print(f"Testing with valid artifact: {artifact_name}")
    try:
        file_path_str = f"res/fiori-api-reference/fiori-compose-ui/{artifact_name}/index.md"
        file_path = BASE_DIR / file_path_str
        content = read_file_content(file_path)

        if content and "Error" not in content:
            print(f"Successfully retrieved content for {artifact_name} ({len(content)} chars).")
        else:
            print(f"Failed to get content for {artifact_name}: {content}")
            return False
    except Exception as e:
        print(f"Test failed for valid artifact with exception: {e}")
        return False

    # Test with an invalid artifact
    invalid_artifact_name = "com.does.not.exist"
    print(f"Testing with invalid artifact: {invalid_artifact_name}")
    try:
        file_path_str = f"res/fiori-api-reference/fiori-compose-ui/{invalid_artifact_name}/index.md"
        file_path = BASE_DIR / file_path_str
        read_file_content(file_path)
        # If this doesn't fail, the test should fail
        print("Test failed: Expected an error for invalid artifact, but none was raised.")
        return False
    except FileNotFoundError:
        print("Correctly handled invalid artifact (FileNotFoundError).")
        return True
    except Exception as e:
        print(f"Test failed for invalid artifact with an unexpected exception: {e}")
        return False

async def test_search_docs():
    """Test searching across documentation files."""
    print("\nTesting search_docs...")
    
    # Test search for "Fiori" (should be common)
    search_dirs = [API_REF_DIR, FEATURE_GUIDES_DIR]
    results = search_in_files(search_dirs, "Fiori", max_results=10)
    
    print(f"Search for 'Fiori' returned {len(results)} results")
    if results:
        print("Sample results:")
        for i, result in enumerate(results[:3]):  # Show first 3
            if "error" in result:
                print(f"  Error: {result['error']}")
            else:
                print(f"  {i+1}. {result['path']}:{result['line']} - {result['match'][:100]}...")
    
    return len(results) > 0

async def main():
    """Run all tests."""
    print("SAP Fiori MCP Server Test Suite")
    print("=" * 40)
    
    tests = [
        test_list_api_refs,
        test_list_feature_guides,
        test_get_api_ref,
        test_get_api_ref_by_artifact,
        test_get_feature_guide,
        test_search_docs
    ]
    
    results = []
    for test in tests:
        try:
            result = await test()
            results.append(result)
        except Exception as e:
            print(f"Test {test.__name__} failed with exception: {e}")
            results.append(False)
    
    print("\n" + "=" * 40)
    print("Test Results:")
    for i, (test, result) in enumerate(zip(tests, results)):
        status = "PASS" if result else "FAIL"
        print(f"  {test.__name__}: {status}")
    
    passed = sum(results)
    total = len(results)
    print(f"\nOverall: {passed}/{total} tests passed")
    
    if passed == total:
        print("✅ All tests passed! Server is ready.")
    else:
        print("❌ Some tests failed. Check the implementation.")

if __name__ == "__main__":
    asyncio.run(main())
