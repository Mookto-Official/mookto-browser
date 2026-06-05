# Mookto Browser - PyQt5

A Chrome-like web browser built with PyQt5 and PyQtWebEngine.

## Features

- **Tabbed Browsing**: Open multiple tabs, close tabs, switch between tabs
- **Navigation Controls**: Back, Forward, Refresh, Stop, and Home buttons
- **Address Bar**: Enter URLs or search queries directly
- **Modern UI**: Chrome-inspired styling with clean interface
- **Status Bar**: Shows loading progress and page status
- **Menu System**: Quick access to browser functions

## Requirements

- Python 3.6 or higher
- PyQt5 5.15.10
- PyQtWebEngine 5.15.6

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install PyQt5==5.15.10 PyQtWebEngine==5.15.6
```

## Usage

Run the browser:
```bash
python main.py
```

## How to Use

1. **Navigate to a URL**: Type a URL in the address bar and press Enter
2. **Search**: Type a search query in the address bar and press Enter (will search on Google)
3. **New Tab**: Click the + button or use the menu (Menu → New Tab)
4. **Close Tab**: Click the X on the tab or use the menu (Menu → Close Tab)
5. **Navigation**: Use the back, forward, refresh, stop, and home buttons
6. **Menu**: Click the menu button (⋮) for additional options

## Features Details

### Address Bar
- Automatically adds https:// to URLs without protocol
- Searches Google if no domain is detected
- Updates to show current page URL

### Tab Management
- Click + to add new tab
- Click X on tab to close it
- Click tab to switch between pages
- Last tab cannot be closed (closes browser instead)

### Navigation
- **Back**: Go to previous page in history
- **Forward**: Go to next page in history
- **Refresh**: Reload current page
- **Stop**: Stop page loading
- **Home**: Go to Google homepage

## Project Structure

```
browser/
├── main.py           # Main browser application
├── requirements.txt  # Python dependencies
└── README.md        # This file
```

## Technical Details

- Uses `QWebEngineView` for web page rendering
- Implements `QTabWidget` for tab management
- Custom styling with Qt stylesheets for Chrome-like appearance
- JavaScript and remote URL access enabled

## Notes

- This browser uses the Chromium engine through PyQtWebEngine
- Default homepage is Google
- Search queries are sent to Google
- Browser history is per-session (not persisted)

## License

This is a demonstration project for educational purposes.
