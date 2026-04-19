import os
import sys
import inspect
import traceback
import collections
import math
import heapq
import itertools
import functools
from typing import *

# --- 1. Stub Classes & Functions ---
# Often missing from repos, these are standard node classes for trees/linked lists.
class ListNode:
    def __init__(self, val=0, next=None):
            self.val = val
            self.next = next

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class UndirectedGraphNode:
    def __init__(self, x=0, neighbors=None):
        self.label = x
        self.neighbors = neighbors if neighbors is not None else []

# Stub for problem 157
def read4(buf4: List[str]) -> int:
    return 0

# --- 2. Environment Setup ---
# Pre-populate globals to bypass "missing import" errors automatically.
BASE_GLOBALS = {
    # Standard libraries commonly used without importing
    'collections': collections,
    'math': math,
    'heapq': heapq,
    'itertools': itertools,
    'functools': functools,
    
    # Common specific imports
    'defaultdict': collections.defaultdict,
    'Counter': collections.Counter,
    'deque': collections.deque,
    'reduce': functools.reduce,
    
    # Common type hints (often missing 'from typing import ...')
    'List': List, 'Dict': Dict, 'Set': Set, 'Tuple': Tuple, 
    'Optional': Optional, 'Union': Union, 'Any': Any,
    
    # Data structures
    'ListNode': ListNode,
    'TreeNode': TreeNode,
    'UndirectedGraphNode': UndirectedGraphNode,
    'read4': read4,
}

# --- 3. Dummy Data Generator ---
import inspect
from typing import Any

_PARAM_EMPTY = inspect.Parameter.empty

_LIST_KEYWORDS = ('list', 'arr', 'nums', 'res', 'token', 'forward', 'backward', 'used', 'flowerbed', 'ratings', 'vals')

_EXACT_NAME_DISPATCH = {
    's': "test_string",
    'string': "test_string",
    'word': "test_string",
    'words': "test_string",
    'a': "1010",
    'b': "1010",
    't': "test_string",
    'queries': [[0, 1], [1, 2]],
    'emails': ["test@example.com", "hello@world.com"],
}

_EXACT_NAME_MATRIX = frozenset({'matrix', 'grid', 'board', 'm'})
_EXACT_NAME_LINKED = frozenset({'head', 'l1', 'l2'})
_EXACT_NAME_TREE = frozenset({'root', 'p', 'q', 'tree', 't1', 't2'})

_ANNOTATION_TYPE_MAP = {
    int: 10,
    float: 10,
    str: "hello_world",
    bool: True,
    dict: {"key": "value"},
}


def generate_dummy_input(param: inspect.Parameter) -> Any:
    """
    Attempts to generate a fake input based on type hints or parameter names.
    If no types are known, defaults to 0 or None.
    """
    annotation = param.annotation
    name = param.name.lower()

    if annotation is _PARAM_EMPTY:
        result = _EXACT_NAME_DISPATCH.get(name)
        if result is not None:
            return result

        if name in _EXACT_NAME_MATRIX:
            return [[0]*9 for _ in range(9)]
        if name in _EXACT_NAME_LINKED:
            return ListNode(1, ListNode(2))
        if name in _EXACT_NAME_TREE:
            return TreeNode(1, TreeNode(2), TreeNode(3))

        if 'num' in name and name != 'nums':
            return 1

        for kw in _LIST_KEYWORDS:
            if kw in name:
                return [1, 2, 3]

        if 'str' in name:
            return "test_string"
        if 'node' in name:
            return TreeNode(1)

        return 1

    # Fast path for common built-in annotation types
    direct = _ANNOTATION_TYPE_MAP.get(annotation)
    if direct is not None:
        return direct

    # Check for list/tuple type hints directly
    if annotation is list:
        return [1, 2]
    if annotation is tuple:
        return [1, 2]

    ann_str = str(annotation).lower()

    if 'list' in ann_str or 'tuple' in ann_str:
        if 'int' in ann_str:
            return [1, 2, 3, 4]
        if 'str' in ann_str:
            return ["a", "b", "c"]
        if 'list' in ann_str.replace('list', '', 1):
            return [[1, 2], [3, 4]]
        return [1, 2]
    if 'str' in ann_str:
        return "hello_world"
    if 'int' in ann_str or 'float' in ann_str:
        return 10
    if 'bool' in ann_str:
        return True
    if 'dict' in ann_str:
        return {"key": "value"}
    if 'treenode' in ann_str:
        return TreeNode(1, TreeNode(2), TreeNode(3))
    if 'listnode' in ann_str:
        return ListNode(1, ListNode(2))

    return None

# --- 4. Main Execution Logic ---
def run_solution_file(filepath: str):
    print(f"\n{'-'*60}")
    print(f"📄 Processing: {filepath}")

    # Read the file content
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            code = f.read()
    except Exception as e:
        print(f"❌ Failed to read file: {e}")
        return

    # Create a fresh copy of globals for this specific file execution
    file_globals = dict(BASE_GLOBALS)

    try:
        # Execute the code in the isolated global dictionary
        # This registers the `Solution` class into `file_globals`
        exec(code, file_globals)
    except Exception as e:
        print(f"❌ Syntax or Import Error during loading:\n{traceback.format_exc()}")
        return

    if 'Solution' not in file_globals:
        print("⏭️  Skipped: No 'Solution' class found in file.")
        return

    try:
        # Instantiate the solution class
        sol_class = file_globals['Solution']
        sol_instance = sol_class()

        # Find the single method in the class (ignoring built-in dunder methods)
        methods = [
            (name, func) for name, func in inspect.getmembers(sol_instance, predicate=inspect.ismethod)
            if not name.startswith('__')
        ]

        if not methods:
            print("❌ Error: Solution class has no valid methods.")
            return

        target_method_name, target_method = methods[0]
        print(f"🔍 Found target method: {target_method_name}")

        # Inspect parameters to build dummy inputs
        sig = inspect.signature(target_method)
        kwargs = {}

        for param_name, param in sig.parameters.items():
            kwargs[param_name] = generate_dummy_input(param)

        print(f"🧪 Auto-generated inputs: {kwargs}")

        # Execute the method!
        result = target_method(**kwargs)
        print(f"✅ Execution Successful! Result:\n -> {result}")

    except Exception as e:
        print(f"❌ Error during execution:\n{traceback.format_exc()}")

def main(directory_path: str):
    try:
        entries = os.scandir(directory_path)
    except (NotADirectoryError, FileNotFoundError):
        print(f"❌ Directory not found: {directory_path}")
        return

    def _process_dir(path):
        try:
            scanner = os.scandir(path)
        except PermissionError:
            return
        with scanner:
            subdirs = []
            for entry in scanner:
                try:
                    if entry.is_file(follow_symlinks=False):
                        if entry.name.endswith('.py'):
                            run_solution_file(entry.path)
                    elif entry.is_dir(follow_symlinks=False):
                        subdirs.append(entry.path)
                except OSError:
                    continue
            for d in subdirs:
                _process_dir(d)

    entries.close()
    _process_dir(directory_path)

if __name__ == "__main__":
    if len(sys.argv) < 1:
        print("Usage: python run.py")
        sys.exit(1)
        
    target_dir = "python"
    main(target_dir)