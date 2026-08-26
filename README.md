# Simple SQLite Manager

A lightweight, user-friendly graphical interface for managing SQLite databases, built entirely in Python using `customtkinter` and standard `tkinter` libraries. 

This tool allows you to easily connect to existing databases, create new ones, manage tables, and manipulate data without writing a single line of SQL.

## Features

* **Database Management:** 
  * Create new `.db` files from scratch.
  * Connect to and open existing SQLite database files.
* **Table Management:**
  * Browse existing tables via a dropdown menu.
  * Create new tables and define custom columns and data types (e.g., TEXT, INTEGER).
  * Add new columns to existing tables on the fly.
* **Data Manipulation:**
  * View all table data in a clean, scrollable grid view.
  * Add new rows (records) directly into the selected table.
* **Exporting:**
  * Select specific rows in the data grid and export them instantly to a `.txt` file for easy sharing or external use.

## Prerequisites

To run this application, you need Python installed on your system along with the `customtkinter` library. Standard libraries like `sqlite3` and `tkinter` are included with Python by default.

### Installation

1. Clone or download this repository to your local machine.
2. Install the required third-party library using pip:

```bash
pip install customtkinter

```

## How to Run

Navigate to the directory containing the script and run it via your terminal or command prompt:

```bash
python main.py

```

*(Note: Replace `main.py` with the actual name of your Python file if it's different).*

## Usage Guide

### 1. Connecting to a Database

* Launch the application and you will start on the **Connect** tab.
* Click **Create New Database File** to start a fresh `.db` file, or **Open Existing Database File** to browse your computer for an existing SQLite database.
* The status label will update to show which database you are currently connected to.

### 2. Exploring and Editing Data

* Switch to the **Explorer** tab.
* Use the **Table** dropdown to select the table you want to view.
* The data will populate in the grid below. You can use the vertical and horizontal scrollbars to navigate large datasets.

### 3. Modifying the Database

* **Create New Table:** Click this button in the top menu, name your table, and define your columns (Name and Type). Click "Add Another Column" if you need more fields, then click "Create Table".
* **Add Column:** Click the "Add Column" button at the bottom to append a new column to the currently active table.
* **Add Row:** Click the "Add Row" button to insert new data into the active table. A dialog will prompt you to fill in the values for each column.

### 4. Exporting Data

* Highlight the rows you want to export by clicking on them in the data grid (hold `Ctrl` or `Shift` to select multiple rows).
* Click **Export Selected to TXT**.
* Choose where to save the file. The exported text file will include column headers and the selected row data separated by commas.

## Tutorial
https://softwarejournal.blog/blog/simple-sqlite-database-manager-python-customtkinter/

## Built With

* [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) - Modern and customizable python UI-library based on Tkinter.
* [SQLite3](https://docs.python.org/3/library/sqlite3.html) - Standard Python library for SQLite database integration.

