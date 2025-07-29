"""
Core functions for dict-help module.
"""

from typing import Dict, Any, Union


def nest(flat_dict: Dict[str, Any], separator: str = ">>") -> Dict[str, Any]:
    """
    Convert a flat dictionary to a nested dictionary using the given separator.
    
    Args:
        flat_dict: A dictionary with keys that may contain the separator
        separator: The string used to separate nested levels in keys
        
    Returns:
        A nested dictionary structure
        
    Example:
        >>> flat_dict = {
        ...     "painting>>color": "red",
        ...     "interior>>color": "blue",
        ...     "exterior>>color": "green",
        ...     "exterior>>size>>x": 10,
        ...     "exterior>>size>>y": 20,
        ... }
        >>> nested = nest(flat_dict, ">>")
        >>> print(nested)
        {
            "painting": {"color": "red"},
            "interior": {"color": "blue"},
            "exterior": {
                "color": "green",
                "size": {"x": 10, "y": 20}
            }
        }
    """
    nested_dict = {}
    
    for key, value in flat_dict.items():
        keys = key.split(separator)
        current_dict = nested_dict
        
        # Navigate through all keys except the last one
        for k in keys[:-1]:
            if k not in current_dict:
                current_dict[k] = {}
            current_dict = current_dict[k]
        
        # Set the value for the last key
        current_dict[keys[-1]] = value
    
    return nested_dict


def nest_integrate(original_dict: Dict[str, Any], flat_dict: Dict[str, Any], 
                  separator: str = ">>", overwrite: bool = False) -> Dict[str, Any]:
    """
    Integrate a flat dictionary into an existing nested dictionary.
    
    Args:
        original_dict: The existing nested dictionary to integrate into
        flat_dict: A dictionary with keys that may contain the separator
        separator: The string used to separate nested levels in keys
        overwrite: Whether to overwrite existing values in original_dict
        
    Returns:
        A nested dictionary with integrated values
        
    Example:
        >>> original = {
        ...     "painting": {"color": "red"},
        ...     "exterior": {"color": "yellow"}
        ... }
        >>> flat = {
        ...     "exterior>>color": "green",
        ...     "exterior>>size>>x": 10,
        ...     "exterior>>size>>y": 20,
        ...     "interior>>color": "blue"
        ... }
        >>> result = nest_integrate(original, flat, ">>", overwrite=True)
        >>> print(result)
        {
            "painting": {"color": "red"},
            "exterior": {
                "color": "green",
                "size": {"x": 10, "y": 20}
            },
            "interior": {"color": "blue"}
        }
    """
    import copy
    result_dict = copy.deepcopy(original_dict)
    
    for key, value in flat_dict.items():
        keys = key.split(separator)
        current_dict = result_dict
        
        # Navigate through all keys except the last one
        for k in keys[:-1]:
            if k not in current_dict:
                current_dict[k] = {}
            elif not isinstance(current_dict[k], dict):
                # If the intermediate key exists but is not a dict, 
                # we need to decide whether to overwrite
                if overwrite:
                    current_dict[k] = {}
                else:
                    # Skip this key if we can't navigate through it and overwrite is False
                    break
            current_dict = current_dict[k]
        else:
            # This else belongs to the for loop and executes if the loop completed normally
            # Set the value for the last key
            last_key = keys[-1]
            if last_key not in current_dict or overwrite:
                current_dict[last_key] = value
    
    return result_dict


def flatten(nested_dict: Dict[str, Any], separator: str = ">>") -> Dict[str, Any]:
    """
    Convert a nested dictionary to a flat dictionary using the given separator.
    
    Args:
        nested_dict: A nested dictionary structure
        separator: The string used to separate nested levels in keys
        
    Returns:
        A flat dictionary with concatenated keys
        
    Example:
        >>> nested = {
        ...     "painting": {"color": "red"},
        ...     "interior": {"color": "blue"},
        ...     "exterior": {
        ...         "color": "green",
        ...         "size": {"x": 10, "y": 20}
        ...     }
        ... }
        >>> flat = flatten(nested, ">>")
        >>> print(flat)
        {
            "painting>>color": "red",
            "interior>>color": "blue", 
            "exterior>>color": "green",
            "exterior>>size>>x": 10,
            "exterior>>size>>y": 20
        }
    """
    flat_dict = {}
    
    def _flatten_recursive(obj: Dict[str, Any], prefix: str = ""):
        for key, value in obj.items():
            new_key = f"{prefix}{separator}{key}" if prefix else key
            
            if isinstance(value, dict):
                _flatten_recursive(value, new_key)
            else:
                flat_dict[new_key] = value
    
    _flatten_recursive(nested_dict)
    return flat_dict
