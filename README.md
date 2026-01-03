# Personal Finance Tracker

A command-line based personal finance tracker that helps you manage your expenses, track spending by category, and generate financial reports.

## Features

- Add, view, and manage expenses
- Categorize expenses for better tracking
- Generate monthly reports and statistics
- Export data to CSV format
- Backup and restore functionality
- Search and filter expenses

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/finance-tracker.git
   cd finance-tracker
   ```

2. Create and activate a virtual environment (recommended):
   ```bash
   # Windows
   python -m venv venv
   .\venv\Scripts\activate
   
   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Run the application:
   ```bash
   python run.py
   ```

2. Follow the on-screen menu to manage your finances.

## Commands

- **Add Expense**: Record a new expense with amount, category, and description
- **View Expenses**: List all recorded expenses
- **Search Expenses**: Find expenses by keyword or category
- **Monthly Report**: Generate a summary of expenses for a specific month
- **Category Breakdown**: View spending by category
- **Export Data**: Save your expenses to a CSV file
- **Backup/Restore**: Create or restore from a backup

## Project Structure

```
finance-tracker/
├── data/                   # Data storage
│   ├── backup/             # Backup files
│   └── exports/            # Exported data files
├── finance_tracker/        # Main package
│   ├── __init__.py
│   ├── expense.py          # Expense class
│   ├── expense_manager.py  # Expense management logic
│   ├── file_handler.py     # File operations
│   └── reports.py          # Reporting functionality
├── tests/                  # Unit tests
├── .gitignore
├── README.md
├── requirements.txt
├── run.py                  # Entry point
└── setup.py                # Package configuration
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
