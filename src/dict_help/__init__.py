"""
Dict Help - A utility module for converting between flat and nested dictionaries.

This module provides functions to convert flat dictionaries to nested dictionaries
and vice versa, using a configurable separator to define the nesting structure.
"""

from .core import nest, nest_integrate, flatten

__version__ = "0.1.0"
__author__ = "Tell Hensel"
__email__ = "git@t3l.ls"

__all__ = ["nest", "nest_integrate", "flatten"]
