# EventPulse

Automate workflows the moment an event happens.

## Features

- Monitor any folder in real time
- Automatically organize files
- PDF automation
- CSV automation
- Image automation
- Dashboard with statistics
- Activity tracking
- Search and filter history
- CSV export
- Settings page
- Rule statistics

## Screenshots

### Dashboard Monitoring

Shows the selected folder, monitoring controls, dashboard statistics, and the current monitoring status.

![Dashboard Monitoring](screenshots/dashboard-monitoring.png)

---

### Dashboard Activity

Displays recent automation activity and updated processing statistics after files have been processed.

![Dashboard Activity](screenshots/dashboard-activity.png)

---

### Automation History

Shows the complete automation history, including processed files, applied rules, destinations, and statuses.

![History](screenshots/history-page.png)

---

### Settings

Displays the configured automation rules, destination folders, monitoring status, and application information.

![Settings](screenshots/settings-page.png)

## Technologies

- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript
- Watchdog

## Project Structure

```text
EventPulse
│
├── app.py
├── config.py
├── db.py
├── monitor.py
├── rules.py
├── eventpulse.db
│
├── templates
│   ├── index.html
│   ├── history.html
│   └── settings.html
│
├── static
│   ├── style.css
│   └── script.js
│
├── Documents
├── Data
└── Images
```

## Installation

```bash
git clone <repository-url>
cd EventPulse

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

python app.py
```

## Usage

1. Enter a folder path.
2. Save the folder.
3. Start monitoring.
4. Add files to the watched folder.
5. View automation results on the dashboard.
6. Check the history page.
7. Review application settings.