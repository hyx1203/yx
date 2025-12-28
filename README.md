# YX - Your eXtensions Organizer

A simple and practical CLI tool to help you organize files in directories by extension, size, or other criteria.

## Features

- **Organize by Extension**: Automatically sort files into folders based on their file extensions
- **Organize by Size**: Group files into small/medium/large categories based on customizable size thresholds
- **List Files**: View files in a directory with optional size and date information
- **Dry Run Mode**: Preview changes before actually moving files
- **Smart Conflict Handling**: Automatically handles filename conflicts by adding numerical suffixes

## Installation

### Using pip (recommended)

```bash
pip install -e .
```

### Direct usage

```bash
python3 yx.py [command] [options]
```

## Usage

### Organize files by extension

Organize files in the current directory:
```bash
yx organize
```

Organize files in a specific directory:
```bash
yx organize -d ~/Downloads
```

Preview changes without moving files (dry run):
```bash
yx organize -d ~/Downloads --dry-run
```

### Organize files by size

Organize files into small/medium/large folders:
```bash
yx organize -d ~/Downloads -m size
```

Customize size thresholds (default: small < 1MB, large > 10MB):
```bash
yx organize -d ~/Downloads -m size --small-mb 0.5 --large-mb 20
```

### List files

List all files in a directory:
```bash
yx list -d ~/Documents
```

List with file sizes and modification dates:
```bash
yx list -d ~/Documents --size --date
```

## Examples

```bash
# Organize Downloads folder by file extension (preview first)
yx organize -d ~/Downloads --dry-run
yx organize -d ~/Downloads

# Organize by size with custom thresholds
yx organize -d ~/Documents -m size --small-mb 2 --large-mb 50

# List files with details
yx list -d ~/Pictures --size --date
```

## Command Reference

### `organize`

Organize files in a directory.

**Options:**
- `-d, --directory`: Directory to organize (default: current directory)
- `-m, --method`: Organization method: `extension` or `size` (default: extension)
- `--dry-run`: Preview changes without moving files
- `--small-mb`: Size threshold for small files in MB (default: 1)
- `--large-mb`: Size threshold for large files in MB (default: 10)

### `list`

List files in a directory.

**Options:**
- `-d, --directory`: Directory to list (default: current directory)
- `--size`: Show file sizes
- `--date`: Show modification dates

## Requirements

- Python 3.6 or higher
- No external dependencies (uses only Python standard library)

## License

MIT License

## Contributing

Contributions are welcome! Feel free to submit issues or pull requests.
