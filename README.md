# CognitraPy

### A Python Library for Organizing, Storing, Searching and Managing Information

<p align="center">
  <strong>Created and developed by Subhrojit Ghosh</strong>
</p>

<p align="center">
  <a href="https://pypi.org/project/cognitrapy/"><img src="https://img.shields.io/pypi/v/cognitrapy?color=blue&label=PyPI%20Version" alt="PyPI Version"></a>
  <a href="https://pypi.org/project/cognitrapy/"><img src="https://img.shields.io/pypi/pyversions/cognitrapy" alt="Python Versions"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-green.svg" alt="MIT License"></a>
  <a href="https://github.com/Subhrojit-Ghosh777/CognitraPy"><img src="https://img.shields.io/badge/GitHub-CognitraPy-black?logo=github" alt="GitHub Repository"></a>
</p>

---

## About CognitraPy

**CognitraPy** is a Python library designed to make information management simple and accessible through an easy-to-use programming interface.

It provides a straightforward way to store information under topics, retrieve previously stored information, search for specific topics and remove information when it is no longer needed.

The project aims to provide a simple foundation for developers who want to experiment with structured information management and build applications that work with organized data.

CognitraPy is designed with simplicity, readability and extensibility in mind.

## Creator

**Subhrojit Ghosh** is the creator and developer of CognitraPy.

CognitraPy was developed as an independent Python project with the goal of creating a useful, accessible and expandable library for information management.

- **Project:** CognitraPy
- **Creator:** Subhrojit Ghosh
- **Programming Language:** Python
- **Package Name:** `cognitrapy`
- **Current Release:** 0.1.0
- **License:** MIT
- **Distribution:** PyPI

## Installation

Install CognitraPy directly from the Python Package Index (PyPI).

### Using pip

```bash
pip install cognitrapy
```

### On Windows

If the `pip` command is not recognised, use:

```powershell
py -m pip install cognitrapy
```

### Verify installation

```python
import cognitrapy

print(cognitrapy.__version__)
```

## Quick Start

Getting started with CognitraPy requires only a few lines of Python code.

### 1. Import the library

```python
from cognitrapy import CognitraChecker
```

### 2. Create an instance

```python
checker = CognitraChecker()
```

### 3. Add information

```python
checker.add("Python", "Python is a programming language")
checker.add("Creator", "Subhrojit Ghosh")
```

### 4. Display stored information

```python
print(checker.show())
```

### 5. Search for information

```python
print(checker.search("Python"))
```

### Complete example

```python
from cognitrapy import CognitraChecker

# Create a CognitraPy instance
checker = CognitraChecker()

# Store information
checker.add("Programming", "Python is beginner-friendly")
checker.add("Project", "CognitraPy")
checker.add("Creator", "Subhrojit Ghosh")

# Display all stored information
print(checker.show())

# Search for a topic
print(checker.search("Programming"))

# Remove a topic
print(checker.remove("Project"))
```

## Core Functionality

CognitraPy provides the following core operations:

| Method | Purpose |
|---|---|
| `add(topic, fact)` | Add information under a topic |
| `show()` | Display all stored information |
| `search(topic)` | Retrieve information associated with a topic |
| `remove(topic)` | Remove a topic and its associated information |

### Understanding the methods

**1. `add(topic, fact)`**

Stores a piece of information under a specified topic.

```python
checker.add("Science", "Earth revolves around the Sun")
```

**2. `show()`**

Returns the complete collection of stored information.

```python
print(checker.show())
```

**3. `search(topic)`**

Retrieves information associated with a particular topic.

```python
print(checker.search("Science"))
```

**4. `remove(topic)`**

Removes a topic and its associated information.

```python
checker.remove("Science")
```

## How CognitraPy Organizes Information

CognitraPy organizes information using topics and their associated facts.

Conceptually, information is represented in a dictionary-like structure:

```python
{
    "Python": [
        "Python is a programming language"
    ],
    "Creator": [
        "Subhrojit Ghosh"
    ]
}
```

This organization makes it straightforward to retrieve information using a topic.

## Applications and Use Cases

CognitraPy can serve as a starting point for projects involving:

- Simple information management systems.
- Topic-based data organization.
- Small knowledge collections.
- Educational Python projects.
- Experimental knowledge-management applications.
- Prototypes that require basic information storage and retrieval.

Developers can also use CognitraPy as a foundation for experimenting with more advanced information-management features.

## Important Notes and Limitations

- **In-memory storage:** Information is stored in the checker instance's memory.
- **No automatic persistence:** Stored information does not automatically survive program termination.
- **No external database required:** The basic functionality does not require a database server.
- **No automatic fact verification:** CognitraPy stores information; it does not independently verify whether a statement is true.
- **No guaranteed semantic conflict detection:** Different facts under a topic should not automatically be interpreted as logically contradictory.

These limitations describe the basic release and help set accurate expectations for developers.

## Requirements

- Python 3.10 or newer.
- pip for installation.

No external database server is required for the core functionality.

## Project Structure

```text
CognitraPy/
│
├── cognitrapy/
│   ├── __init__.py
│   └── checker.py
│
├── README.md
├── LICENSE
├── .gitignore
└── pyproject.toml
```

## Development and Contributions

Contributions, suggestions, bug reports and ideas are welcome.

If you would like to contribute:

1. Fork the repository.
2. Create a new branch for your changes.
3. Make your improvements.
4. Test your changes.
5. Submit a pull request describing your contribution.

Please keep contributions clear, useful and consistent with the project's goals.

For bugs or suggestions, open an issue in the GitHub repository.

## Future Development

CognitraPy is intended to grow over time.

Possible future development areas include:

- Expanded information-management functionality.
- Improved data validation.
- More flexible data import and export.
- Persistent storage options.
- Additional developer utilities.
- Improved documentation and testing.
- A modular architecture for future extensions.

These are development directions, not promises that these features are already available.

## Links

| Resource | Link |
|---|---|
| GitHub Repository | https://github.com/Subhrojit-Ghosh777/CognitraPy |
| PyPI Package | https://pypi.org/project/cognitrapy/ |
| PyPI Release 0.1.0 | https://pypi.org/project/cognitrapy/0.1.0/ |

## License

CognitraPy is distributed under the **MIT License**.

See the [LICENSE](LICENSE) file for the complete license terms.

## Acknowledgements

Thank you to everyone who explores, installs, tests, uses or contributes to CognitraPy.

Every suggestion and contribution can help the project improve.

---

<p align="center">
  <strong>CognitraPy</strong>
  <br>
  Created and developed by <strong>Subhrojit Ghosh</strong>
  <br>
  <em>Building a foundation for simpler information management with Python.</em>
</p>