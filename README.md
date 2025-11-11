# Clock App

A simple Textual-based terminal application that displays the current time and updates every second.

## Installation

1. Ensure you have Python 3.8 or higher installed on your system.

2. Install the required dependencies using pip:
   ```bash
   pip install -r requirements.txt
   ```

   Or install the packages directly:
   ```bash
   pip install textual textual-dev
   ```

## Running the Application

To run the clock app, execute:
```bash
python main.py
```

The application will display the current time in the terminal, updating every second.

## Development Commands

The following commands are useful for Textual development:

### `python -m textual`
This command runs the Textual development tools. It provides access to various Textual utilities and development features, such as:
- Running Textual apps in development mode
- Accessing Textual's built-in development tools
- Testing and debugging Textual applications

### `uvx --python 3.12 textual-demo`
This command uses `uvx` (a tool runner from the `uv` package manager) to run the `textual-demo` package with Python 3.12. The `textual-demo` package contains example Textual applications that demonstrate various features and capabilities of the Textual framework. This is useful for:
- Learning how to use Textual
- Seeing example implementations
- Understanding Textual's features and widgets

**Note:** To use `uvx`, you'll need to have `uv` installed. You can install it via:
```bash
pip install uv
```