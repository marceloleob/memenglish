-- ===========================
-- Users Table
-- ===========================
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    fullname TEXT NOT NULL,
    username TEXT UNIQUE NOT NULL,
    email TEXT UNIQUE,
    password_hash TEXT NOT NULL,
    my_level TEXT CHECK(my_level IN ('A1','A2','B1','B2','C1','C2')),
    daily_goal INTEGER DEFAULT 10,
    email_notifications INTEGER DEFAULT 0,
    daily_reminder INTEGER DEFAULT 0,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- ===========================
-- Words Table
-- ===========================
CREATE TABLE IF NOT EXISTS words (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    word TEXT NOT NULL,
    translation TEXT,
    example TEXT,
    level TEXT CHECK(level IN ('A1','A2','B1','B2','C1','C2')) NOT NULL
);

-- ===========================
-- User's Progress
-- ===========================
CREATE TABLE IF NOT EXISTS user_words (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    word_id INTEGER NOT NULL,
    status TEXT CHECK(status IN ('know','unknown','review')) NOT NULL,
    times_shown INTEGER DEFAULT 0,
    times_correct INTEGER DEFAULT 0,
    last_seen_at DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (word_id) REFERENCES words(id),

    UNIQUE(user_id, word_id)
);
