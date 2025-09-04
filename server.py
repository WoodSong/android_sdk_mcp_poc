#!/usr/bin/env python3
"""
SAP Fiori Jetpack Compose UI SDK Documentation MCP Server

This server provides tools to access SAP Fiori documentation files:
- API references from res/fiori-api-reference/
- Feature guides from res/fiori-feature-guides/compose/
"""

import asyncio
import json
import logging
import os
import re
from pathlib import Path
from typing import Any, Dict, List, Optional

from mcp.server import Server
from mcp.server.models import InitializationOptions
from mcp.server.stdio import stdio_server
from mcp.server.lowlevel.server import NotificationOptions
from mcp.types import (
    Resource,
    Tool,
    TextContent,
    ImageContent,
    EmbeddedResource,
    LoggingLevel
)

# Import dokka_locate functions
from dokka_locate import build_mapping, load_mapping, should_rebuild_mapping

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("sap-fiori-mcp-server")

# Initialize the MCP server
server = Server("sap-fiori-mcp-server")

# Base paths for documentation
BASE_DIR = Path(__file__).parent.parent  # Go up one level from server directory
API_REF_DIR = BASE_DIR / "res" / "fiori-api-reference"
FEATURE_GUIDES_DIR = BASE_DIR / "res" / "fiori-feature-guides" / "compose"
PROJECT_SETUP_MD = BASE_DIR / "res" / "fiori-project-setup" / "Setting_Up_Android_Project_Using_SAP_fiori.md"

# FQN mapping constants
PACKAGE_LIST = API_REF_DIR / "fiori-compose-ui" / "package-list"
FQN_MAP_PATH = BASE_DIR / "fqn_mapping.json"


# Constants
MAX_FILE_SIZE = 200 * 1024  # 200KB limit
MAX_SEARCH_RESULTS = 2000

# FQN mapping cache
FQN_MAP: Optional[Dict[str, str]] = None


def ensure_fqn_mapping() -> Dict[str, str]:
    """Ensure FQN mapping is loaded, rebuilding if necessary."""
    global FQN_MAP
    
    if FQN_MAP is not None:
        return FQN_MAP
    
    logger.info("[Setup] Loading FQN mapping...")
    
    try:
        # Check if we need to rebuild the mapping
        if should_rebuild_mapping(str(PACKAGE_LIST), str(FQN_MAP_PATH)):
            logger.info("[Setup] FQN mapping is outdated or missing, rebuilding...")
            entries_count = build_mapping(str(PACKAGE_LIST), str(FQN_MAP_PATH))
            if entries_count == 0:
                logger.error("[Error] Failed to build FQN mapping")
                FQN_MAP = {}
                return FQN_MAP
        
        # Load the mapping
        FQN_MAP = load_mapping(str(FQN_MAP_PATH))
        if FQN_MAP is None:
            logger.error("[Error] Failed to load FQN mapping")
            FQN_MAP = {}
        else:
            logger.info(f"[Setup] FQN mapping loaded with {len(FQN_MAP)} entries")
        
        return FQN_MAP
    
    except Exception as e:
        logger.error(f"[Error] Failed to ensure FQN mapping: {e}")
        FQN_MAP = {}
        return FQN_MAP


def validate_path(file_path: Path, base_dir: Path) -> bool:
    """Validate that the file path is within the allowed base directory."""
    try:
        resolved_path = file_path.resolve()
        resolved_base = base_dir.resolve()
        return resolved_path.is_relative_to(resolved_base)
    except (OSError, ValueError):
        return False


def find_markdown_files(base_dir: Path, pattern: Optional[str] = None) -> List[str]:
    """Find all markdown files in the base directory, optionally filtered by regex pattern."""
    logger.info(f"[API] Searching for markdown files in: {base_dir}")
    
    if not base_dir.exists():
        logger.error(f"[Error] Base directory does not exist: {base_dir}")
        return []
    
    markdown_files = []
    
    try:
        for md_file in base_dir.rglob("*.md"):
            if md_file.is_file():
                relative_path = str(md_file.relative_to(BASE_DIR))
                
                # Apply regex filter if provided
                if pattern:
                    try:
                        if not re.search(pattern, relative_path, re.IGNORECASE):
                            continue
                    except re.error as e:
                        logger.error(f"[Error] Invalid regex pattern '{pattern}': {e}")
                        continue
                
                markdown_files.append(relative_path)
        
        logger.info(f"[API] Found {len(markdown_files)} markdown files")
        return sorted(markdown_files)
    
    except Exception as e:
        logger.error(f"[Error] Failed to search markdown files: {e}")
        return []


def read_file_content(file_path: Path) -> str:
    """Read and return file content with size limit."""
    logger.info(f"[API] Reading file: {file_path}")
    
    try:
        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        
        file_size = file_path.stat().st_size
        if file_size > MAX_FILE_SIZE:
            logger.warning(f"[API] File size ({file_size} bytes) exceeds limit ({MAX_FILE_SIZE} bytes)")
            # Read only the first part of the file
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read(MAX_FILE_SIZE)
            return content + f"\n\n[TRUNCATED - File size exceeded {MAX_FILE_SIZE} bytes limit]"
        
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        logger.info(f"[API] Successfully read file ({len(content)} characters)")
        return content
    
    except Exception as e:
        logger.error(f"[Error] Failed to read file {file_path}: {e}")
        raise


def search_in_files(base_dirs: List[Path], pattern: str, max_results: int = MAX_SEARCH_RESULTS) -> List[Dict[str, Any]]:
    """Search for pattern in markdown files and return matches with context."""
    logger.info(f"[API] Searching for pattern: {pattern}")
    
    results = []
    
    try:
        regex = re.compile(pattern, re.IGNORECASE)
    except re.error as e:
        logger.error(f"[Error] Invalid regex pattern '{pattern}': {e}")
        return [{"error": f"Invalid regex pattern: {e}"}]
    
    for base_dir in base_dirs:
        if not base_dir.exists():
            continue
            
        for md_file in base_dir.rglob("*.md"):
            if not md_file.is_file():
                continue
                
            try:
                with open(md_file, 'r', encoding='utf-8') as f:
                    lines = f.readlines()
                
                for line_num, line in enumerate(lines, 1):
                    if regex.search(line):
                        # Get context (2 lines before and after)
                        start_line = max(0, line_num - 3)
                        end_line = min(len(lines), line_num + 2)
                        context_lines = lines[start_line:end_line]
                        
                        results.append({
                            "path": str(md_file.relative_to(BASE_DIR)),
                            "line": line_num,
                            "match": line.strip(),
                            "context": "".join(context_lines).strip()
                        })
                        
                        if len(results) >= max_results:
                            logger.warning(f"[API] Search results truncated at {max_results} matches")
                            return results
            
            except Exception as e:
                logger.error(f"[Error] Failed to search in file {md_file}: {e}")
                continue
    
    logger.info(f"[API] Search completed with {len(results)} matches")
    return results


def search_best_feature_guides(keyword: str, limit: int = 2) -> List[Dict[str, Any]]:
    """Search for the most relevant feature guide files based on keyword scoring."""
    logger.info(f"[API] Searching for best feature guides with keyword: '{keyword}', limit: {limit}")

    if not FEATURE_GUIDES_DIR.exists():
        logger.error(f"[Error] Feature guides directory does not exist: {FEATURE_GUIDES_DIR}")
        return []

    scored_files = []
    keyword_lower = keyword.lower()

    try:
        for md_file in FEATURE_GUIDES_DIR.rglob("*.md"):
            if not md_file.is_file():
                continue

            score = 0
            relative_path = str(md_file.relative_to(BASE_DIR))

            # Score based on filename (5 points if keyword appears in filename)
            filename = md_file.stem.lower()
            if keyword_lower in filename:
                score += 5
                logger.info(f"[API] Filename match for '{relative_path}': +5 points")

            # Score based on content occurrences
            try:
                with open(md_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                content_lower = content.lower()
                content_matches = content_lower.count(keyword_lower)
                score += content_matches

                if content_matches > 0:
                    logger.info(f"[API] Content matches for '{relative_path}': +{content_matches} points")

            except Exception as e:
                logger.error(f"[Error] Failed to read file {md_file} for scoring: {e}")
                continue

            # Only include files with score > 0
            if score > 0:
                scored_files.append({
                    "path": md_file,
                    "relative_path": relative_path,
                    "score": score,
                    "path_length": len(relative_path)
                })

        # Sort by score (desc), then by path length (asc), then alphabetically
        scored_files.sort(key=lambda x: (-x["score"], x["path_length"], x["relative_path"]))

        # Take top 'limit' files
        top_files = scored_files[:limit]
        logger.info(f"[API] Selected {len(top_files)} files from {len(scored_files)} candidates")

        # Build result with full content
        results = []
        for file_info in top_files:
            try:
                content = read_file_content(file_info["path"])
                results.append({
                    "resource": {
                        "uri": file_info["relative_path"],
                        "score": file_info["score"],
                        "text": content
                    }
                })
                logger.info(f"[API] Added result: {file_info['relative_path']} (score: {file_info['score']})")
            except Exception as e:
                logger.error(f"[Error] Failed to read content for {file_info['relative_path']}: {e}")
                continue

        return results

    except Exception as e:
        logger.error(f"[Error] Failed to search feature guides: {e}")
        return []


def search_best_api_refs(keyword: str, limit: int = 5) -> List[Dict[str, Any]]:
    """Search for the most relevant API reference files based on keyword scoring.

    Scoring:
    - Filename match: 10 points (higher weight)
    - Content occurrences: 1 point each occurrence of keyword
    """
    logger.info(f"[API] Searching for best API references with keyword: '{keyword}', limit: {limit}")

    if not API_REF_DIR.exists():
        logger.error(f"[Error] API reference directory does not exist: {API_REF_DIR}")
        return []

    scored_files = []
    keyword_lower = keyword.lower()

    try:
        for md_file in API_REF_DIR.rglob("*.md"):
            if not md_file.is_file():
                continue

            score = 0
            relative_path = str(md_file.relative_to(BASE_DIR))

            # Score based on filename (10 points if keyword appears in filename - higher weight)
            filename = md_file.stem.lower()
            if keyword_lower in filename:
                score += 10
                logger.info(f"[API] Filename match for '{relative_path}': +10 points")

            # Score based on content occurrences (1 point per occurrence)
            try:
                with open(md_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                content_lower = content.lower()
                content_matches = content_lower.count(keyword_lower)
                score += content_matches

                if content_matches > 0:
                    logger.info(f"[API] Content matches for '{relative_path}': +{content_matches} points")

            except Exception as e:
                logger.error(f"[Error] Failed to read file {md_file} for scoring: {e}")
                continue

            # Only include files with score > 0
            if score > 0:
                scored_files.append({
                    "path": md_file,
                    "relative_path": relative_path,
                    "score": score,
                    "path_length": len(relative_path)
                })

        # Sort by score (desc), then by path length (asc), then alphabetically
        scored_files.sort(key=lambda x: (-x["score"], x["path_length"], x["relative_path"]))

        # Take top 'limit' files
        top_files = scored_files[:limit]
        logger.info(f"[API] Selected {len(top_files)} files from {len(scored_files)} candidates")

        # Build result with full content
        results = []
        for file_info in top_files:
            try:
                content = read_file_content(file_info["path"])
                results.append({
                    "resource": {
                        "uri": file_info["relative_path"],
                        "score": file_info["score"],
                        "text": content
                    }
                })
                logger.info(f"[API] Added result: {file_info['relative_path']} (score: {file_info['score']})")
            except Exception as e:
                logger.error(f"[Error] Failed to read content for {file_info['relative_path']}: {e}")
                continue

        return results

    except Exception as e:
        logger.error(f"[Error] Failed to search API references: {e}")
        return []


@server.list_tools()
async def handle_list_tools() -> List[Tool]:
    """List available tools."""
    logger.info("[Setup] Listing available tools")
    
    return [
        Tool(
            name="list_api_refs",
            description="Search the most matched SAP Android Fiori Compose-based component API reference documents based on keyword and return the top results with scores",
            inputSchema={
                "type": "object",
                "properties": {
                    "keyword": {
                        "type": "string",
                        "description": "Keyword or phrase to search for in API reference documents"
                    },
                    "limit": {
                        "type": "integer",
                        "description": "Maximum number of results to return (default: 3, max: 10)",
                        "default": 3,
                        "minimum": 1,
                        "maximum": 10
                    }
                },
                "required": ["keyword"]
            }
        ),
        Tool(
            name="get_build_setup",
            description="This tool MUST be called to setup Android project using SAP Fiori compose-based components.",
            inputSchema={
                "type": "object",
                "properties": {}
            }
        ),
        Tool(
            name="get_api_ref",
            description="Search the SAP Android Fiori Compose-based component API reference by fully qualified name",
            inputSchema={
                "type": "object",
                "properties": {
                    "fqn": {
                        "type": "string",
                        "description": "Fully-qualified class/function name (e.g., com.sap.cloud.mobile.fiori.compose.appbar.ui.FioriScaffold)"
                    }
                },
                "required": ["fqn"]
            }
        ),
        # Tool(
        #     name="list_feature_guides",
        #     description="List all feature guide markdown files in res/fiori-feature-guides/compose/",
        #     inputSchema={
        #         "type": "object",
        #         "properties": {
        #             "filter": {
        #                 "type": "string",
        #                 "description": "Optional regex pattern to filter file paths"
        #             }
        #         }
        #     }
        # ),
        Tool(
            name="get_feature_guide",
            description="Search for SAP Android Fiori Compose-Based Component guides based on keyword",
            inputSchema={
                "type": "object",
                "properties": {
                    "keyword": {
                        "type": "string",
                        "description": "Keyword or phrase to search for in feature guides"
                    },
                    "limit": {
                        "type": "integer",
                        "description": "Maximum number of results to return (default: 2, max: 10)",
                        "default": 2,
                        "minimum": 1,
                        "maximum": 10
                    }
                },
                "required": ["keyword"]
            }
        )
        # ,
        # Tool(
        #     name="search_docs",
        #     description="Search for a pattern across all documentation files",
        #     inputSchema={
        #         "type": "object",
        #         "properties": {
        #             "pattern": {
        #                 "type": "string",
        #                 "description": "Regex pattern to search for"
        #             },
        #             "scope": {
        #                 "type": "string",
        #                 "enum": ["api", "feature", "all"],
        #                 "description": "Scope of search: 'api' for API references, 'feature' for feature guides, 'all' for both",
        #                 "default": "all"
        #             }
        #         },
        #         "required": ["pattern"]
        #     }
        # )
    ]


@server.call_tool()
async def handle_call_tool(name: str, arguments: Dict[str, Any]) -> List[TextContent]:
    """Handle tool calls."""
    logger.info(f"[API] Tool called: {name} with arguments: {arguments}")
    
    try:
        if name == "list_api_refs":
            keyword = arguments.get("keyword", "")
            limit = arguments.get("limit", 3)

            if not keyword:
                raise ValueError("Keyword is required for API reference search")

            # Validate limit
            if limit < 1 or limit > 10:
                raise ValueError("Limit must be between 1 and 10")

            results = search_best_api_refs(keyword, limit)
            return [TextContent(type="text", text=json.dumps(results, indent=2))]
        
        elif name == "get_build_setup":
            # return content of file '../res/fiori-project-setup/Setting_Up_Android_Project_Using_SAP_fiori.md' 
            return [TextContent(type="text", text=read_file_content(PROJECT_SETUP_MD))]
            # return [TextContent(type="text", text=f"Error: {str(e)}")]

        elif name == "get_api_ref":
            fqn = arguments.get("fqn", "")
            
            if not fqn:
                raise ValueError("FQN is required for API reference lookup")
            
            # Ensure FQN mapping is loaded
            fqn_mapping = ensure_fqn_mapping()
            
            # Look up the relative path for this FQN
            relative_path = fqn_mapping.get(fqn)
            if not relative_path:
                raise ValueError(f"FQN not found: {fqn}. Available FQNs can be found using list_api_refs or search_docs.")
            
            # Construct full file path - the relative_path from mapping is relative to API_REF_DIR
            file_path = API_REF_DIR / relative_path
            
            # Validate path is still under API_REF_DIR
            if not validate_path(file_path, API_REF_DIR):
                raise ValueError(f"Invalid resolved path: {relative_path}. Must be under res/fiori-api-reference/")
            
            content = read_file_content(file_path)
            return [TextContent(type="text", text=content)]
        
        elif name == "list_feature_guides":
            filter_pattern = arguments.get("filter")
            files = find_markdown_files(FEATURE_GUIDES_DIR, filter_pattern)
            return [TextContent(type="text", text=str(files))]
        
        elif name == "get_feature_guide":
            keyword = arguments.get("keyword", "")
            limit = arguments.get("limit", 2)
            
            if not keyword:
                raise ValueError("Keyword is required for feature guide search")
            
            # Validate limit
            if limit < 1 or limit > 10:
                raise ValueError("Limit must be between 1 and 10")
            
            results = search_best_feature_guides(keyword, limit)
            return [TextContent(type="text", text=json.dumps(results, indent=2))]
        
        elif name == "search_docs":
            pattern = arguments.get("pattern", "")
            scope = arguments.get("scope", "all")
            
            if not pattern:
                raise ValueError("Pattern is required for search")
            
            search_dirs = []
            if scope in ["api", "all"]:
                search_dirs.append(API_REF_DIR)
            if scope in ["feature", "all"]:
                search_dirs.append(FEATURE_GUIDES_DIR)
            
            results = search_in_files(search_dirs, pattern)
            return [TextContent(type="text", text=str(results))]
        
        else:
            raise ValueError(f"Unknown tool: {name}")
    
    except Exception as e:
        logger.error(f"[Error] Tool {name} failed: {e}")
        return [TextContent(type="text", text=f"Error: {str(e)}")]


async def main():
    """Main entry point for the server."""
    logger.info("[Setup] Starting SAP Fiori MCP Server...")
    
    # Verify base directories exist
    if not API_REF_DIR.exists():
        logger.warning(f"[Setup] API reference directory not found: {API_REF_DIR}")
    else:
        logger.info(f"[Setup] API reference directory found: {API_REF_DIR}")
    
    if not FEATURE_GUIDES_DIR.exists():
        logger.warning(f"[Setup] Feature guides directory not found: {FEATURE_GUIDES_DIR}")
    else:
        logger.info(f"[Setup] Feature guides directory found: {FEATURE_GUIDES_DIR}")
    
    # Run the server
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="sap-fiori-mcp-server",
                server_version="1.0.0",
                capabilities=server.get_capabilities(
                    NotificationOptions(),
                    {}
                ),
            ),
        )


if __name__ == "__main__":
    asyncio.run(main())
