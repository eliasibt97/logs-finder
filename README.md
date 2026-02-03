# Log Finder 🔍

Log Finder is a lightweight Python utility designed to scan large log files and extract only the lines that match a predefined set of identifiers. It focuses on efficiency, clarity, and ease of extension, making it ideal for troubleshooting and log analysis workflows.

---

## Features

- Reads search identifiers from a centralized index file
- Scans multiple `.log` files line by line
- Matches numeric identifiers embedded in unstructured log lines
- Writes matched results to a timestamped output file
- Generates execution logs for traceability and debugging
- Uses environment variables for flexible configuration

---

## Project Structure

```
.
├── app.py
├── logger.py
├── search/
│   └── index.txt
├── inputs/
│   └── *.log
├── outputs/
│   └── *.log
├── .env
└── README.md
```

---

## Requirements

- Python 3.10 or higher
- python-dotenv

Install dependencies:

```bash
pip install python-dotenv
```

---

## Environment Configuration

Create a `.env` file in the project root:

```env
SEARCH_DIR=search
INPUTS_DIR=inputs
OUTPUTS_DIR=outputs
```

---

## How It Works

1. Loads search identifiers from `search/index.txt`
2. Extracts the numeric portion of each identifier
3. Iterates through all `.log` files in the `inputs` directory
4. Searches each line for matching numeric values
5. Writes matching lines to a timestamped file in `outputs`
6. Logs execution details and match statistics

---

## Usage

1. Run the script with:

```bash
python app.py
```

After execution, matched log entries will be written to the `outputs` directory, and execution details will be recorded via the logger.

---

## Notes

- Designed to handle large log files efficiently
- Processes files line by line to minimize memory usage
- Safely ignores encoding errors when reading logs
- Structured for easy extension and refactoring

---

## Future Improvements

- Command-line arguments with argparse
- Optimized regex-based searching
- Duplicate match prevention
- Unit and integration tests
- Parallel log file processing

---

## License

MIT License

Made with ❤️ by Eliasib Toris