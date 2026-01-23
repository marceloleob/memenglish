# MemEnglish

#### Video Demo: `https://youtu.be/memenglish-demo-video-fictional`

#### Description:

I always had a big difficulty increasing my English vocabulary. Thinking about this problem, I decided to build a system that helps me, and others, memorize words more effectively. I named the system MemEnglish, which is a combination of *Memorize* and *English*.

This project is something I plan to develop much more in the future, with the goal of creating a free mobile application to help people who face the same challenges I do.

My main goal was to create a vocabulary learning platform based on the **spaced repetition** technique.This is a scientifically proven method that helps optimize the retention of new words in your memory. In this system, users can register easily by providing just a name, a username, and a password.

Improve Your English One Word at a Time!

PS.: I intend to buy the domain www.memenglish.com.br because it's cheaper than the ".com" domain and also because, for now, it only offers translation in **Portuguese**.

<br />

## Pages when User is Logged In

#### **Dashboard**

After logging in, the user gets access to the Dashboard, which displays key metrics to track their progress. These metrics include:

* Total words registered in the system (starting with a base of 548 words).
* Total words the user marked as 'known'.
* Total words the user marked as 'needing review' or 'unknown'.
* Sequential practice days: This counter resets if the user misses a day of practice.
* Total new words seen today.
* Progress graph based on the total number of words in the system.
* List of the four most recently interacted words.

#### **Flashcards**

* The learning game starts with one word shown on a card.
* The user can see the word's difficulty level based on the European scale (A1, A2, B1, B2, C1, C2).
* When the user clicks the card, it flips over to show details like the Portuguese translation and an example sentence using the word.
* Below the card, the user can respond with "I don't know," "Need to review," or "I know" to signal their familiarity with the word.
* Above the card, the user can track their progress within the current session.
* By default, this session presents 10 words, but the user can change this value on the Profile page.

#### **My Words**

* This page shows a detailed table with all the words the user has already encountered, along with their recorded response.
* The user can filter the table by:
* * Level (A1 to C2);
* * Status (Know, Needs review, or Unknown)
* * Order by ascending/descending alphabet, or sort by the newest or oldest words.
* * They can also adjust the number of words shown per page.
* At the end of each word's row, a button opens a modal with more details.
* * This modal returns word details saved in the local database and uses an **External Dictionary API** to fetch rich additional data.
* * From this same screen, the user can click another button that opens the "Youglish" website in a new tab, showing a YouTube video where the word is used in context.

#### **Profile**

On this page, the user can update their personal information, change their password, and adjust their preferences, such as:
* Setting their current English proficiency level.
* Changing the target number of new words per flashcard session.
* Option to permanently delete the account.

<br />

## Pages when User is Logged Out

#### **Home**

This page includes a description of how the system works, links to create a new account or log in, and displays an example of how the flashcards function by showing a random word every time the page reloads.

#### **Login**

The dedicated page for logging into the system.

#### **Register**

The page for creating a new user account.

<br />


## Project Architecture and File Analysis

The project employs a clear and scalable structure, separating code into distinct areas for better maintenance and readability.

#### **Python Core (`app/`)**

This folder contains all the application logic, business rules, and the structure of the application itself.

| File/Folder | Purpose and Function |
| :--- | :--- |
| `__init__.py` | The main application factory. It contains the `create_app()` function, which is responsible for setting up the Flask application instance, configuring extensions, and registering all the Blueprints (`site_routes`, `user_routes`). |
| `models/` | This is the Model layer, dealing directly with the database. Files here define classes and methods to handle data queries for the respective tables (`users`, `words`, `user_words`), ensuring that route logic remains clean of SQL queries. |
| `routes/` | The Controller layer, housing the Flask Blueprints. `site_routes.py` manages public endpoints like `/`, `/login`, and `/register`. `user_routes.py` handles all the routes requiring authentication, such as `/dashboard`, `/profile`, and the AJAX endpoints for word details. |
| `helpers.py` | A central utility file. It hosts useful helper functions like the `@login_required` decorator, functions for calculating visual elements (`badge_color`), date utilities (`days_since_last_seen`), and validation logic (`is_valid_email`). |

#### **Configuration and Initialization (`config/`)**

This directory is dedicated to setting up the environment and the database structure.

| File/Folder | Purpose and Function |
| :--- | :--- |
| `setup.py` | This is the executable script that you run initially (`python config/setup.py`). It orchestrates the database setup, calling the functions to create the tables (`script.sql`) and populate them with test data (`seed.sql`). |
| `script.sql` | Contains the necessary SQL `CREATE TABLE` commands to define the relational schema of the database (`users`, `words`, `user_words`). |
| `seed.sql` | Contains SQL `INSERT` statements used to pre-populate the database with necessary initial data, such as base words or a test admin account. |

#### **Resources (Frontend Assets and Templates)**

This is where all user interface elements and styling reside.

| File/Folder | Purpose and Function |
| :--- | :--- |
| `resources/static/` | Holds all static files. `css/style.css` is the main stylesheet. The `js/` directory separates frontend logic by domain (`site/` for login flow, `user/` for application interactivity like `flashcard.js` and `words.js`). `favicon.ico` provides the small browser tab icon. |
| `resources/views/` | Contains the Jinja2 templates. |
| `views/layouts/` | Defines the two primary base templates: `site.html` (for unauthenticated public pages) and `user.html` (for the authenticated dashboard, including navigation and sidebar structure). |
| `views/partials/` | Stores small, reusable HTML snippets, such as `messages.html`, which handles the rendering of dynamic feedback messages using Flask's `flash()` system. |
| `views/site/` and `views/user/` | Contain the specific HTML content that extends the layouts for each individual page of the application. |

<br />

## Getting Started

To install and run MemEnglish on your local machine, follow these steps:

1.  **Clone the Repository:**
    ```bash
    git clone [your-repo-url]
    cd [project-folder]
    ```
2.  **Setup the Environment:**
    Create a virtual environment to manage dependencies:
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use: venv\Scripts\activate
    ```
3.  **Install Dependencies:**
    Install the required Python packages (Flask, requests, etc.):
    ```bash
    pip install -r requirements.txt
    ```
4.  **Initialize the Database:**
    Run the setup script to create the `memenglish.db` file and populate all tables:
    ```bash
    python config/setup.py
    ```
5.  **Run the Application:**
    Start the Flask development server:
    ```bash
    python app.py
    ```
    The application will be accessible at `http://127.0.0.1:5000/`.

---

## Technical References and Key Concepts

During the development of MemEnglish, several core technologies and concepts were crucial for building a stable and effective application. Below are the key resources and tools used:

### 1. Core Framework and Language

* **Python Language (3.11+):** The primary language used for all back-end logic, data manipulation, and scripting.
* **Flask Framework:** A lightweight and flexible microframework for Python. It was used to handle routing, HTTP requests, and template rendering.
    * *Concept Focus:* Using Flask Blueprints for modularity (`site_routes`, `user_routes`).
* **Jinja2 Templating Engine:** Used within Flask to render dynamic HTML content, handling loops, conditional logic, and template inheritance (`user.html`, `site.html`).

### 2. Data and Authentication

* **SQLite3:** The chosen database engine for simplicity and portability in development. The Python `sqlite3` module was used for direct database interactions and executing SQL scripts.
* **Flask Session Management:** The `session` object was essential for managing user state after login. It stores key user data (`user_id`, `username`, `mylevel`) securely across multiple requests.
* **Authentication Logic:** Implementation of user login (`User.authenticate`) and security checks (`@login_required` decorator) to protect authenticated routes.

### 3. Development Tools and Assistance

* **External API Integration:** The `requests` library was used specifically to make external HTTP calls (GET requests) to dictionary services as [Free Dictionary API](https://dictionaryapi.dev/), enriching word data.
* **GitHub Codespaces / VS Code:** The environment used for development and testing.
* **Google Gemini (AI Assistant):** Used as a powerful assistant for debugging complex Python errors (e.g., `AttributeError` with `request.get`), CSS, and template pages.

### 4. Conceptual References

The development process involved several conceptual guides to ensure best practices:

* **Spaced Repetition Theory:** Scientific principles guiding the Flashcard logic.
* **Flask Application Structure (MVC Pattern):** Guiding the separation of Models (data), Views (templates) and Controllers (routes/application logic).
* **HTTP Status Codes:** Used for handling API responses (e.g., checking for `response.status_code == 200` and catching `404` errors).

