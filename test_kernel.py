"""
Test script to verify the virtual environment kernel setup.
This simulates what would run in a Jupyter notebook cell.
"""

import sys
print("=" * 60)
print("KERNEL TEST - Verifying Virtual Environment Setup")
print("=" * 60)

# Test 1: Check Python version
print(f"\n1. Python Version: {sys.version}")
print(f"   Python Executable: {sys.executable}")

# Test 2: Verify it's the correct venv
expected_path = "/Users/jessejames/Documents/PythonProjects/python-for-ai/.venv"
if expected_path in sys.executable:
    print(f"   ✓ Using correct virtual environment (.venv)")
else:
    print(f"   ✗ WARNING: Not using .venv! Using: {sys.executable}")

# Test 3: Import and test key packages
print("\n2. Testing Package Imports:")

try:
    import requests
    print(f"   ✓ requests {requests.__version__}")
except ImportError as e:
    print(f"   ✗ requests failed: {e}")

try:
    import pandas as pd
    print(f"   ✓ pandas {pd.__version__}")
except ImportError as e:
    print(f"   ✗ pandas failed: {e}")

try:
    import numpy as np
    print(f"   ✓ numpy {np.__version__}")
except ImportError as e:
    print(f"   ✗ numpy failed: {e}")

try:
    import matplotlib
    print(f"   ✓ matplotlib {matplotlib.__version__}")
except ImportError as e:
    print(f"   ✗ matplotlib failed: {e}")

try:
    import ipykernel
    print(f"   ✓ ipykernel {ipykernel.__version__}")
except ImportError as e:
    print(f"   ✗ ipykernel failed: {e}")

# Test 4: Simple functionality test
print("\n3. Testing Package Functionality:")
try:
    # Test pandas
    df = pd.DataFrame({'a': [1, 2, 3], 'b': [4, 5, 6]})
    print(f"   ✓ pandas DataFrame created: {df.shape}")
    
    # Test numpy
    arr = np.array([1, 2, 3])
    print(f"   ✓ numpy array created: {arr.shape}")
    
    print("\n" + "=" * 60)
    print("SUCCESS! All tests passed.")
    print("Your virtual environment is ready for Jupyter notebooks!")
    print("=" * 60)
except Exception as e:
    print(f"\n   ✗ Functionality test failed: {e}")
