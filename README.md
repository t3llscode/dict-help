# Dict Help

## Idea

The main purpose of this small module is to provide functions to turn a flat dictionary from an input formular into a nested dictionary. To achieve this, the module uses a flexible notation to define the structure of the nested dicionary within the input dictionary.

If you have an API Endpoint which expects a nested dictionary, you can use this module to convert a flat dictionary (from an input form for example) into the required nested dictionary structure.

You can also use the `nest_integrate` function to integrate a flat dictionary into an existing nested dictionary, which is useful for merging data from different sources, for example if one part of the config is created in the backend and supplemented by user input.

## Installation

Check the [INSTALLATION.md](docs/INSTALLATION.md) file for detailed installation instructions.

## Functions

### nest(flat_dict, separator)

```python
flat_dict = {
    "painting>>color": "red",
    "interior>>color": "blue",
    "exterior>>color": "green",
    "exterior>>size>>x": 10,
    "exterior>>size>>y": 20,
}

nested_dict = dicthelp.nest(flat_dict, ">>")

print(nested_dict)

# Output:
# {
#     "painting": {
#         "color": "red"
#     },
#     "interior": {
#         "color": "blue"
#     },
#     "exterior": {
#         "color": "green",
#         "size": {
#             "x": 10,
#             "y": 20
#         }
#     }
# }
```

### nest_integrate(original_dict, flat_dict, separator, overwrite=False)

```python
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

nested_dict = dicthelp.nest_integrate(original_dict, flat_dict, ">>", overwrite=True)

print(nested_dict)

# Output:
# {
#     "painting": {
#         "color": "red"
#     },
#     "exterior": {
#         "color": "green",
#         "size": {
#             "x": 10,
#             "y": 20
#         }
#     },
#     "interior": {
#         "color": "blue"
#     }
# }

```

### flatten(nested_dict, separator)

```python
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

flat_dict = dicthelp.flatten(nested_dict, ">>")

print(flat_dict)

# Output:
# {
#     "painting>>color": "red",
#     "interior>>color": "blue",
#     "exterior>>color": "green",
#     "exterior>>size>>x": 10,
#     "exterior>>size>>y": 20
# }

```

## Running Tests

To run the test suite:

```bash
python -m tests.test_dicthelp
```