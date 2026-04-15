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
def generate_dummy_input(param: inspect.Parameter) -> Any:
    """
    Attempts to generate a fake input based on type hints or parameter names.
    If no types are known, defaults to 0 or None.
    """
    annotation = param.annotation
    name = param.name.lower()

    # Fallback checking based on parameter name if annotation is missing
    if annotation == inspect.Parameter.empty:
        # Exact matches for common algorithmic variable names
        if name in ['s', 'string', 'word', 'words']:
            return "test_string"
        if name in ['a', 'b']: # Commonly binary strings or ints
            return "1010"
        if name in ['t']:
            return "test_string"
        if name in ['matrix', 'grid', 'board', 'm']:
            # Use 9x9 to safely support Sudoku (problem 37) and general grids
            return [[0]*9 for _ in range(9)]
        if name in ['head', 'l1', 'l2']:
            return ListNode(1, ListNode(2))
        if name in ['root', 'p', 'q', 'tree', 't1', 't2']:
            return TreeNode(1, TreeNode(2), TreeNode(3))
        if name == 'queries':
            return [[0, 1], [1, 2]]
        if name == 'emails':
            return ["test@example.com", "hello@world.com"]

        # Prevent `num` from triggering arrays for variables like `numRows` or `numerator`
        if 'num' in name and name != 'nums':
            return 1

        # Substring matches for lists/arrays
        list_keywords = ['list', 'arr', 'nums', 'res', 'token', 'forward', 'backward', 'used', 'flowerbed', 'ratings', 'vals']
        if any(kw in name for kw in list_keywords):
            return [1, 2, 3]

        if 'str' in name:
            return "test_string"
        if 'node' in name:
            return TreeNode(1)

        return 1 # Default raw value

    ann_str = str(annotation).lower()

    if 'list' in ann_str or 'tuple' in ann_str:
        if 'int' in ann_str:
            return [1, 2, 3, 4]
        if 'str' in ann_str:
            return ["a", "b", "c"]
        if 'list' in ann_str.replace('list', '', 1): # Nested list (e.g. List[List[int]])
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

    return None # Ultimate fallback


# Module-level precomputed structures for generate_dummy_input

_LIST_KEYWORDS = ('list', 'arr', 'nums', 'res', 'token', 'forward', 'backward', 'used', 'flowerbed', 'ratings', 'vals')

def _make_string(name):
    return "test_string"

def _make_binary_string(name):
    return "1010"

def _make_grid(name):
    return [[0]*9 for _ in range(9)]

def _make_listnode(name):
    return ListNode(1, ListNode(2))

def _make_treenode(name):
    return TreeNode(1, TreeNode(2), TreeNode(3))

def _make_queries(name):
    return [[0, 1], [1, 2]]

def _make_emails(name):
    return ["test@example.com", "hello@world.com"]

_NAME_DISPATCH = {
    's': _make_string,
    'string': _make_string,
    'word': _make_string,
    'words': _make_string,
    'a': _make_binary_string,
    'b': _make_binary_string,
    't': _make_string,
    'matrix': _make_grid,
    'grid': _make_grid,
    'board': _make_grid,
    'm': _make_grid,
    'head': _make_listnode,
    'l1': _make_listnode,
    'l2': _make_listnode,
    'root': _make_treenode,
    'p': _make_treenode,
    'q': _make_treenode,
    'tree': _make_treenode,
    't1': _make_treenode,
    't2': _make_treenode,
    'queries': _make_queries,
    'emails': _make_emails,
}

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
    if not os.path.isdir(directory_path):
        print(f"❌ Directory not found: {directory_path}")
        return

    from pathlib import Path
    from concurrent.futures import ThreadPoolExecutor

    py_files = list(Path(directory_path).glob('**/*.py'))

    with ThreadPoolExecutor() as executor:
        executor.map(run_solution_file, (str(p) for p in py_files))

if __name__ == "__main__":
    if len(sys.argv) < 1:
        print("Usage: python run.py")
        sys.exit(1)
        
    target_dir = "python"
    main(target_dir)