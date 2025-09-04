import re
import json
import argparse
import os
import time
import subprocess
import sys
from pathlib import Path

# def extract_dokka_info(dokka_string):
#     """
#     使用正则表达式从 dokka location 字符串中提取信息。

#     :param dokka_string: 输入的 dokka location 字符串。
#     :return: 一个包含 full_qualified_name 和 relative_md_path 的元组，如果匹配失败则返回 None。
#     """
#     # 正则表达式模式 - Updated to handle actual package-list format
#     pattern = r"^\$dokka\.location:(.*?)/PointingToDeclaration/(.*\.md)$"

#     match = re.search(pattern, dokka_string)

#     if match:
#         # 第一个捕获组包含包名和类/函数路径，用斜杠分隔
#         path_for_fqn = match.group(1)
        
#         # 移除参数类型部分（#之后的内容）以获得干净的FQN
#         if '#' in path_for_fqn:
#             path_for_fqn = path_for_fqn.split('#')[0]
        
#         # 将一个或多个连续的斜杠替换为单个点号，以构建完全限定名称
#         # 例如，'//' 替换为 '.'
#         full_qualified_name = re.sub(r'/+', '.', path_for_fqn)

#         # 第二个捕获组是相对 md 文件路径
#         relative_md_path = match.group(2)

#         return full_qualified_name, relative_md_path
    
#     return None, None

def extract_dokka_info(dokka_string):
    """
    使用正则表达式从 dokka location 字符串中提取信息。

    :param dokka_string: 输入的 dokka location 字符串。
    :return: 一个包含 full_qualified_name 和 relative_md_path 的元组，如果匹配失败则返回 None。
    """
    # 正则表达式模式
    pattern = r"^\$dokka\.location:(.*?)(?:/#|/PointingToDeclaration/).*(.*\.md)$"

    match = re.search(pattern, dokka_string)

    if match:
        # 第一个捕获组包含包名和类/函数路径，用斜杠分隔
        path_for_fqn = match.group(1).rstrip('/')
        
        # 将一个或多个连续的斜杠替换为单个点号，以构建完全限定名称
        # 例如，'//' 替换为 '.'
        full_qualified_name = re.sub(r'/+', '.', path_for_fqn)

        # 第二个捕获组是相对 md 文件路径
        relative_md_path = match.group(2)

        return full_qualified_name, relative_md_path
    
    return None, None

def build_mapping(package_list_path, json_out_path):
    """
    从 package-list 文件构建 FQN 到 MD 文件路径的映射，使用流式解析以避免内存问题。
    
    :param package_list_path: package-list 文件路径
    :param json_out_path: 输出 JSON 文件路径
    :return: 映射条目数量
    """
    print(f"[Setup] Building FQN mapping from {package_list_path}...")
    start_time = time.time()
    
    mapping = {}
    processed_lines = 0
    valid_entries = 0
    
    try:
        with open(package_list_path, 'r', encoding='utf-8') as f:
            for line in f:
                processed_lines += 1
                line = line.strip()
                
                if not line or not line.startswith('$dokka.location:'):
                    continue
                
                fqn, md_path = extract_dokka_info(line)
                if fqn and md_path:
                    if fqn in mapping:
                        # add md_path as additional entry
                        # if isinstance(mapping[fqn], list):
                        #     mapping[fqn].append(md_path)
                        # else:
                        #     mapping[fqn] = [mapping[fqn], md_path]
                        if mapping[fqn] != md_path:
                            if isinstance(mapping[fqn], list):
                                mapping[fqn].append(md_path)
                            else:
                                mapping[fqn] = [mapping[fqn], md_path]
                    else:
                        mapping[fqn] = md_path
                    valid_entries += 1
                
                # Progress indicator for large files
                if processed_lines % 10000 == 0:
                    print(f"[Progress] Processed {processed_lines} lines, found {valid_entries} valid entries...")
    
    except FileNotFoundError:
        print(f"[Error] Package list file not found: {package_list_path}")
        return 0
    except Exception as e:
        print(f"[Error] Failed to read package list: {str(e)}")
        return 0
    
    # Save mapping to JSON
    try:
        # Only create directory if the path contains a directory component
        dir_path = os.path.dirname(json_out_path)
        if dir_path:
            os.makedirs(dir_path, exist_ok=True)
        
        with open(json_out_path, 'w', encoding='utf-8') as f:
            json.dump(mapping, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"[Error] Failed to save mapping: {str(e)}")
        return 0
    
    elapsed = time.time() - start_time
    print(f"[Complete] Built mapping with {valid_entries} entries from {processed_lines} lines in {elapsed:.2f}s")
    print(f"[Output] Saved to {json_out_path}")
    
    return valid_entries

def load_mapping(json_path):
    """
    从 JSON 文件加载 FQN 映射。
    
    :param json_path: JSON 文件路径
    :return: 映射字典，失败时返回 None
    """
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"[Error] Mapping file not found: {json_path}")
        return None
    except Exception as e:
        print(f"[Error] Failed to load mapping: {str(e)}")
        return None

def lookup(fqn, mapping):
    """
    在映射中查找 FQN。
    
    :param fqn: 完全限定名
    :param mapping: FQN 映射字典
    :return: MD 文件路径，未找到时返回 None
    """
    return mapping.get(fqn)

def should_rebuild_mapping(package_list_path, json_path):
    """
    检查是否需要重建映射（JSON 不存在或比 package-list 旧）。
    
    :param package_list_path: package-list 文件路径
    :param json_path: JSON 文件路径
    :return: True 如果需要重建
    """
    if not os.path.exists(json_path):
        return True
    
    if not os.path.exists(package_list_path):
        return False
    
    json_mtime = os.path.getmtime(json_path)
    pkg_mtime = os.path.getmtime(package_list_path)
    
    return pkg_mtime > json_mtime

def open_file_macos(file_path):
    """
    在 macOS 上打开文件。
    
    :param file_path: 文件路径
    """
    try:
        subprocess.run(['open', file_path], check=True)
        print(f"[Open] Opened {file_path}")
    except subprocess.CalledProcessError:
        print(f"[Error] Failed to open {file_path}")
    except FileNotFoundError:
        print("[Error] 'open' command not found (not on macOS?)")

def run_self_tests():
    """
    运行内置的单元测试。
    """
    print("=== Running Self Tests ===")
    
    # Test 1: Real package-list format
    str1 = "$dokka.location:com.sap.cloud.mobile.fiori.compose.appbar.ui//FioriScaffold/#androidx.compose.ui.Modifier#com.sap.cloud.mobile.fiori.compose.appbar.ui.FioriScaffoldState#kotlin.Function0[kotlin.Unit]#com.sap.cloud.mobile.fiori.compose.appbar.ui.FioriScrollStrategy#kotlin.Function0[kotlin.Unit]/PointingToDeclaration/fiori-compose-ui/com.sap.cloud.mobile.fiori.compose.appbar.ui/-fiori-scaffold.md"
    fqn1, path1 = extract_dokka_info(str1)
    
    expected_fqn1 = "com.sap.cloud.mobile.fiori.compose.appbar.ui.FioriScaffold."
    expected_path1 = "fiori-compose-ui/com.sap.cloud.mobile.fiori.compose.appbar.ui/-fiori-scaffold.md"
    
    assert fqn1 == expected_fqn1, f"Test 1 FQN failed: expected {expected_fqn1}, got {fqn1}"
    assert path1 == expected_path1, f"Test 1 path failed: expected {expected_path1}, got {path1}"
    print("✓ Test 1 passed")
    
    # Test 2: Another real format
    str2 = "$dokka.location:com.sap.cloud.mobile.fiori.compose.appbar.ui////PointingToDeclaration/fiori-compose-ui/com.sap.cloud.mobile.fiori.compose.appbar.ui/index.md"
    fqn2, path2 = extract_dokka_info(str2)
    
    expected_fqn2 = "com.sap.cloud.mobile.fiori.compose.appbar.ui."
    expected_path2 = "fiori-compose-ui/com.sap.cloud.mobile.fiori.compose.appbar.ui/index.md"
    
    assert fqn2 == expected_fqn2, f"Test 2 FQN failed: expected {expected_fqn2}, got {fqn2}"
    assert path2 == expected_path2, f"Test 2 path failed: expected {expected_path2}, got {path2}"
    print("✓ Test 2 passed")
    
    # Test 3: Performance test with package-list (if exists)
    package_list_path = "res/fiori-api-reference/fiori-compose-ui/package-list"
    if os.path.exists(package_list_path):
        print("✓ Testing streaming parse performance...")
        start_time = time.time()
        count = 0
        
        with open(package_list_path, 'r', encoding='utf-8') as f:
            for i, line in enumerate(f):
                if i >= 1000:  # Only test first 1000 lines
                    break
                line = line.strip()
                if line.startswith('$dokka.location:'):
                    fqn, md_path = extract_dokka_info(line)
                    if fqn and md_path:
                        count += 1
        
        elapsed = time.time() - start_time
        print(f"✓ Parsed 1000 lines in {elapsed:.3f}s, found {count} valid entries")
    else:
        print("⚠ Package list not found, skipping performance test")
    
    print("=== All Tests Passed ===")

def main():
    parser = argparse.ArgumentParser(description="Dokka FQN Lookup Tool")
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Build command
    build_parser = subparsers.add_parser('build', help='Build FQN mapping from package-list')
    build_parser.add_argument('--pkg', required=True, help='Path to package-list file')
    build_parser.add_argument('--out', required=True, help='Output JSON file path')
    
    # Lookup command
    lookup_parser = subparsers.add_parser('lookup', help='Look up FQN in mapping')
    lookup_parser.add_argument('fqn', help='Full qualified name to look up')
    lookup_parser.add_argument('--map', required=True, help='Path to mapping JSON file')
    lookup_parser.add_argument('--open', action='store_true', help='Open the found file (macOS only)')
    lookup_parser.add_argument('--base', help='Base directory for relative paths (for --open)')
    
    # Self-test command
    subparsers.add_parser('selftest', help='Run built-in unit tests')
    
    args = parser.parse_args()
    
    if args.command == 'build':
        build_mapping(args.pkg, args.out)
    
    elif args.command == 'lookup':
        # Auto-rebuild if needed
        if hasattr(args, 'pkg') and should_rebuild_mapping(args.pkg, args.map):
            print("[Auto] Mapping is outdated, rebuilding...")
            build_mapping(args.pkg, args.map)
        
        mapping = load_mapping(args.map)
        if mapping is None:
            sys.exit(1)
        
        result = lookup(args.fqn, mapping)
        if result:
            print(f"Found: {result}")
            
            if args.open:
                if args.base:
                    full_path = os.path.join(args.base, result)
                else:
                    full_path = result
                open_file_macos(full_path)
        else:
            print(f"Not found: {args.fqn}")
            sys.exit(1)
    
    elif args.command == 'selftest':
        run_self_tests()
    
    else:
        parser.print_help()

if __name__ == "__main__":
    # If no arguments provided, run the original examples for backward compatibility
    if len(sys.argv) == 1:
        print("=== Original Examples ===")
        
        # --- 示例 1 ---
        str1 = "$dokka.location:com.sap.cloud.mobile.fiori.compose.sort.model/FioriSwitchFilterConfig.Builder/setColors/#com.sap.cloud.mobile.fiori.compose.switch.ui.FioriSwitchColors/PointingToDeclaration/ fiori-compose-ui/com.sap.cloud.mobile.fiori.compose.sort.model/-fiori-switch-filter-config/-builder/set-colors.md"
        fqn1, path1 = extract_dokka_info(str1)

        print("--- 示例 1 ---")
        if fqn1:
            print(f"原始字符串: {str1}")
            print(f"提取的全限定名 (Full Qualified Name): {fqn1}")
            print(f"提取的相对文件路径 (Relative File Path): {path1}\n")

        # --- 示例 2 ---
        str2 = "$dokka.location:com.sap.cloud.mobile.fiori.compose.avatar.ui//FioriAvatar/#com.sap.cloud.mobile.fiori.compose.avatar.model.FioriAvatarData#androidx.compose.ui.Modifier#androidx.compose.ui.unit.Dp?#kotlin.Boolean#com.sap.cloud.mobile.fiori.compose.avatar.ui.FioriAvatarColors#com.sap.cloud.mobile.fiori.compose.avatar.ui.FioriAvatarTextStyles#com.sap.cloud.mobile.fiori.compose.avatar.ui.FioriAvatarStyles/PointingToDeclaration/ fiori-compose-ui/com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar.md"
        fqn2, path2 = extract_dokka_info(str2)

        print("--- 示例 2 ---")
        if fqn2:
            print(f"原始字符串: {str2}")
            print(f"提取的全限定名 (Full Qualified Name): {fqn2}")
            print(f"提取的相对文件路径 (Relative File Path): {path2}")

        str3 = "$dokka.location:com.sap.cloud.mobile.fiori.compose.appbar.ui//ToolbarLayout/#kotlin.collections.List[androidx.compose.ui.layout.Placeable]#com.sap.cloud.mobile.fiori.compose.appbar.ui.FioriToolbarState#androidx.compose.ui.layout.Placeable.PlacementScope/PointingToDeclaration/\x1ffiori-compose-ui/com.sap.cloud.mobile.fiori.compose.appbar.ui/-toolbar-layout.md"
        fqn3, path3 = extract_dokka_info(str3)
        print("--- 示例 3 ---")
        if fqn3:
            print(f"原始字符串: {str3}")
            print(f"提取的全限定名 (Full Qualified Name): {fqn3}")
            print(f"提取的相对文件路径 (Relative File Path): {path3}")
        
        print("\n=== CLI Usage ===")
        print("python dokka_locate.py build --pkg <package-list> --out <mapping.json>")
        print("python dokka_locate.py lookup <fqn> --map <mapping.json> [--open] [--base <base_dir>]")
        print("python dokka_locate.py selftest")
    else:
        main()
