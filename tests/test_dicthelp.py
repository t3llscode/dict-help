"""
Test script for dict-help module functionality.
"""

import sys
import os

# Try to import installed package first, fallback to local if running from source
try:
    import dict_help
except ImportError:
    sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
    import dict_help


def test_nest():
    """Test the nest function."""
    print("Testing nest function...")
    
    flat_dict = {
        "painting>>color": "red",
        "interior>>color": "blue",
        "exterior>>color": "green",
        "exterior>>size>>x": 10,
        "exterior>>size>>y": 20,
    }
    
    expected = {
        "painting": {
            "color": "red"
        },
        "interior": {
            "color": "blue"
        },
        "exterior": {
            "color": "green",
            "size": {
                "x": 10,
                "y": 20
            }
        }
    }
    
    result = dict_help.nest(flat_dict, ">>")
    print("Input:", flat_dict)
    print("Output:", result)
    print("Expected:", expected)
    print("Test passed:", result == expected)
    print()


def test_nest_integrate():
    """Test the nest_integrate function."""
    print("Testing nest_integrate function...")
    
    original_dict = {
        "painting": {
            "color": "red"
        },
        "exterior": {
            "color": "yellow"
        }
    }

    flat_dict = {
        "exterior>>color": "green",
        "exterior>>size>>x": 10,
        "exterior>>size>>y": 20,
        "interior>>color": "blue"
    }
    
    expected = {
        "painting": {
            "color": "red"
        },
        "exterior": {
            "color": "green",
            "size": {
                "x": 10,
                "y": 20
            }
        },
        "interior": {
            "color": "blue"
        }
    }
    
    result = dict_help.nest_integrate(original_dict, flat_dict, ">>", overwrite=True)
    print("Original:", original_dict)
    print("Flat to integrate:", flat_dict)
    print("Output:", result)
    print("Expected:", expected)
    print("Test passed:", result == expected)
    print()


def test_flatten():
    """Test the flatten function."""
    print("Testing flatten function...")
    
    nested_dict = {
        "painting": {
            "color": "red"
        },
        "interior": {
            "color": "blue"
        },
        "exterior": {
            "color": "green",
            "size": {
                "x": 10,
                "y": 20
            }
        }
    }
    
    expected = {
        "painting>>color": "red",
        "interior>>color": "blue",
        "exterior>>color": "green",
        "exterior>>size>>x": 10,
        "exterior>>size>>y": 20
    }
    
    result = dict_help.flatten(nested_dict, ">>")
    print("Input:", nested_dict)
    print("Output:", result)
    print("Expected:", expected)
    print("Test passed:", result == expected)
    print()


def test_roundtrip():
    """Test that nest and flatten are inverse operations."""
    print("Testing roundtrip (nest -> flatten)...")
    
    original_flat = {
        "a>>b>>c": "value1",
        "a>>d": "value2",
        "e>>f": "value3"
    }
    
    nested = dict_help.nest(original_flat, ">>")
    flattened = dict_help.flatten(nested, ">>")
    
    print("Original flat:", original_flat)
    print("Nested:", nested)
    print("Flattened back:", flattened)
    print("Roundtrip test passed:", original_flat == flattened)
    print()


if __name__ == "__main__":
    print("=" * 50)
    print("Dict-Help Module Tests")
    print("=" * 50)
    print()
    
    test_nest()
    test_nest_integrate()
    test_flatten()
    test_roundtrip()
    
    print("All tests completed!")
