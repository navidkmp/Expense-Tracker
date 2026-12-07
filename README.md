# Expense Tracker

A Django-based expense tracking application that helps users manage, monitor, and analyze their daily expenses through a simple and intuitive dashboard.

## Project Review

  ![Home page](screenshots/Expense-Tracker.webp)
  ![Home page](screenshots/Expense-Tracker1.webp)

---

## Features

- **Add Expenses:** Record expenses with a name, amount, and category.
- **Edit Expenses:** Modify existing expense records.
- **Delete Expenses:** Remove unwanted expense entries.
- **Expense Statistics:** View yearly, monthly, and weekly expense totals.
- **Daily Expense Summary:** Track spending over time.
- **Category Analysis:** See how expenses are distributed across different categories.
- **Interactive Charts:** Visualize spending patterns using Chart.js.
- **Responsive Design:** Access the dashboard on desktop, tablet, and mobile devices.

## Technologies Used

- Python
- Django
- HTML5
- CSS3
- JavaScript
- Chart.js
- SQLite

## Installation

1. Clone the repository:

```bash
git clone https://github.com/navidkmp/Expense-Tracker.git
```

2. Navigate to the project directory:

```bash
cd Expense-Tracker
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Apply database migrations:

```bash
python manage.py migrate
```

7. Start the development server:

```bash
python manage.py runserver
```

8. Open your browser and visit:

```text
http://127.0.0.1:8000/
```

## License

This project is open-source and available for learning and personal use.
