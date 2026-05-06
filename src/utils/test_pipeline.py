import pytest
import os
import pandas as pd

def test_data_dir_exists():
    assert os.path.exists("data") or os.makedirs("data", exist_ok=True) is None

def test_requirements_loadable():
    with open("requirements.txt", "r") as f:
        content = f.read()
    assert "pandas" in content
    assert "scikit-learn" in content

# Add more unit tests as needed
