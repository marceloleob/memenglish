# MemEnglish 📚

![Python](https://img.shields.io/badge/python-3.11+-blue.svg)
![Flask](https://img.shields.io/badge/flask-3.0+-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Status](https://img.shields.io/badge/status-production-success.svg)

> A vocabulary learning platform based on the **spaced repetition** technique to help you improve your English one word at a time.

**🌐 Live Demo:** [www.memenglish.com.br](https://www.memenglish.com.br)

---

## 📖 About

I always had difficulty increasing my English vocabulary. Thinking about this problem, I decided to build a system that helps me, and others, memorize words more effectively. I named it **MemEnglish**, a combination of _Memorize_ and _English_.

This project uses the **spaced repetition** technique, a scientifically proven method that optimizes the retention of new words in your memory. Users can register easily by providing just a name, username, and password.

### 🎯 Key Features

- ✅ **Spaced Repetition Learning System**
- ✅ **Interactive Flashcards**
- ✅ **Progress Tracking Dashboard**
- ✅ **548+ Words Database** (A1 to C2 levels)
- ✅ **External Dictionary API Integration**
- ✅ **Youglish Video Integration**
- ✅ **Customizable Learning Preferences**
- ✅ **Portuguese Translations**

---

## 🖼️ Screenshots

### Dashboard

_Track your progress with detailed metrics and visualizations_

### Flashcards

_Learn new words with an interactive card-flipping experience_

### My Words

_Review and manage all your vocabulary in one place_

---

## 🚀 Features Overview

### When Logged In

#### **📊 Dashboard**

After logging in, users get access to comprehensive metrics:

- Total words registered in the system (starting with 548 words)
- Words marked as 'known'
- Words marked as 'needing review' or 'unknown'
- Sequential practice days counter (resets if you miss a day)
- New words seen today
- Progress graph based on total words
- Four most recently interacted words

#### **🃏 Flashcards**

- Interactive card-flipping learning experience
- Word difficulty levels (A1, A2, B1, B2, C1, C2 - European scale)
- Portuguese translations and example sentences
- Three response options: "I don't know," "Need to review," "I know"
- Session progress tracking
- Customizable session size (default: 10 words)

#### **📝 My Words**

- Comprehensive table of all encountered words
- Filter by:
    - Level (A1 to C2)
    - Status (Know, Needs review, Unknown)
    - Alphabetical order (ascending/descending)
    - Date added (newest/oldest)
- Adjustable words per page
- Detailed word modals with:
    - Local database information
    - External Dictionary API data
    - Youglish video integration

#### **👤 Profile**

- Update personal information
- Change password
- Adjust preferences:
    - Current English proficiency level
    - Target new words per session
    - Account deletion option

### When Logged Out

#### **🏠 Home**

- System description
- Live flashcard example (random word on each reload)
- Quick access to login/register

#### **🔐 Login / Register**

- Simple authentication flow
- Easy account creation

---

## 🏗️ Project Architecture

The project follows a clean, scalable **MVC-inspired** structure:

```
memenglish/
├── app/
│   ├── __init__.py          # Application factory (Flask setup)
│   ├── models/              # Data layer (database queries)
│   │   ├── user.py
│   │   ├── word.py
│   │   └── user_word.py
│   ├── routes/              # Controller layer (Flask Blueprints)
│   │   ├── site_routes.py   # Public routes
│   │   └── user_routes.py   # Authenticated routes
│   └── helpers.py           # Utility functions
├── config/
│   ├── setup.py            # Database initialization script
│   ├── script.sql          # Table creation SQL
│   └── seed.sql            # Initial data population
├── resources/
│   ├── static/
│   │   ├── css/
│   │   └── js/
│   └── views/
│       ├── layouts/        # Base templates
│       ├── partials/       # Reusable components
│       ├── site/           # Public pages
│       └── user/           # Authenticated pages
├── app.py                  # Application entry point
├── requirements.txt        # Python dependencies
└── memenglish.db          # SQLite database
```

### 📁 Key Components

| Component           | Purpose                                                                 |
| ------------------- | ----------------------------------------------------------------------- |
| `app/__init__.py`   | Flask application factory with configuration and Blueprint registration |
| `app/models/`       | Database interaction layer (Users, Words, UserWords)                    |
| `app/routes/`       | Request handlers separated by authentication level                      |
| `app/helpers.py`    | Utilities: `@login_required`, validators, date helpers                  |
| `config/setup.py`   | Database initialization orchestrator                                    |
| `resources/static/` | Frontend assets (CSS, JavaScript, images)                               |
| `resources/views/`  | Jinja2 templates with inheritance                                       |

---

## 💻 Getting Started

### Prerequisites

- Python 3.11+
- pip (Python package manager)
- Git

### Local Installation

1. **Clone the Repository**

    ```bash
    git clone https://github.com/marceloleob/memenglish.git
    cd memenglish
    ```

2. **Create Virtual Environment**

    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3. **Install Dependencies**

    ```bash
    pip install -r requirements.txt
    ```

4. **Set Up Environment Variables**

    ```bash
    cp .env.example .env
    # Edit .env and add your SECRET_KEY
    ```

5. **Initialize Database**

    ```bash
    python config/setup.py
    ```

6. **Run the Application**

    ```bash
    python app.py
    ```

7. **Access the App**

    Open your browser and navigate to `http://127.0.0.1:5000/`

---

## 🌐 Production Deployment

The application is currently deployed on **Digital Ocean** using:

- **Ubuntu 24.04 Server**
- **Nginx** as reverse proxy
- **Gunicorn** as WSGI server
- **Supervisor** for process management
- **Cloudflare** for DNS and SSL
- **SQLite3** database

---

## 🛠️ Tech Stack

### Backend

- **Python 3.11+**
- **Flask 3.0+** - Web framework
- **SQLite3** - Database
- **Flask-Session** - Session management
- **Requests** - HTTP library for API calls

### Frontend

- **HTML5 / CSS3**
- **Jinja2** - Template engine
- **jQuery 3.7.1**
- **Bootstrap 5.3.8**

### External APIs

- **[Free Dictionary API](https://dictionaryapi.dev/)** - Word definitions and examples
- **[Youglish](https://youglish.com/)** - Video pronunciation examples

### DevOps

- **Nginx** - Web server
- **Gunicorn** - WSGI server
- **Supervisor** - Process manager
- **Cloudflare** - DNS and CDN
- **Digital Ocean** - Hosting

---

## 📚 Learning Resources

Key concepts and technologies used in this project:

- **Spaced Repetition Theory** - Scientific principles for effective learning
- **Flask MVC Pattern** - Separation of concerns (Models, Views, Controllers)
- **RESTful API Design** - Clean endpoint structure
- **Session Management** - Secure user authentication
- **SQL Database Design** - Relational data modeling
- **Jinja2 Templating** - Dynamic HTML generation

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Marcelo Leopold**

- GitHub: [@marceloleob](https://github.com/marceloleob)
- LinkedIn: [Your LinkedIn](https://www.linkedin.com/in/marcelo-leopold/)
- Website: [memenglish.com.br](https://www.memenglish.com.br)

---

## 🙏 Acknowledgments

- Thanks to the Flask community for excellent documentation
- Free Dictionary API for providing word data
- Youglish for video pronunciation examples
- All contributors and users who provide feedback

---

## 📧 Contact

Have questions or suggestions? Feel free to reach out!

- Open an issue on [GitHub Issues](https://github.com/marceloleob/memenglish/issues)
- Email: marceloleob@gmail.com

---

<div align="center">

**⭐ If you found this project helpful, please consider giving it a star!**

Made with ❤️ by Marcelo Leopold

</div>
