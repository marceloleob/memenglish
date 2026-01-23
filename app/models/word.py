from app import get_db
from app.helpers import badge_color, bg_badge_color


class Word:

    def __init__(self, id=None, word=None, translation=None, example=None, level=None):
        self.id = id
        self.word = word
        self.translation = translation
        self.example = example
        self.level = level


    @staticmethod
    def get_random_word():
        """ Searches for a random word """
        db = get_db()
        return db.execute(
            """
            SELECT
                word, translation, example
            FROM words
            ORDER BY RANDOM()
            LIMIT 1
            """).fetchone()

    @staticmethod
    def get_random(userId, myLevel):
        """ Searches for a word to show in flashcards game """
        db = get_db()

        # Create WHERE clauses dynamically
        wheres = ["w.id NOT IN (SELECT word_id FROM user_words WHERE user_id = ?)"]
        params = [userId]

        if myLevel != "RANDOM":
            wheres = ["w.level = ?"]
            params = [myLevel]

        whereSQL = " AND ".join(wheres)

        # Try to find a word NEVER SEEN before
        row = db.execute(
            f"""
            SELECT
                id, word, translation, example, level
            FROM words w
            WHERE {whereSQL}
            ORDER BY RANDOM()
            LIMIT 1
            """,
            params
        ).fetchone()

        if row:
            # Returns the Word object and the progress
            return {
                'word': Word(*row),
                'progress': None
            }

        # If there are no new words, look for the word seen the longest time ago
        row = db.execute(
            """
            SELECT
                w.id, w.word, w.translation, w.example, w.level,
                uw.status, uw.times_shown, uw.times_correct, uw.last_seen_at
            FROM user_words uw
            JOIN words w ON w.id = uw.word_id
            WHERE uw.user_id = ?
            ORDER BY uw.last_seen_at ASC, RANDOM()
            LIMIT 1
            """,
            (userId,)
        ).fetchone()

        if row:
            # Returns the Word object and the progress
            return {
                'word': Word(row['id'], row['word'], row['translation'], row['example'], row['level']),
                'progress': {
                    'status': row['status'],
                    'times_shown': row['times_shown'],
                    'times_correct': row['times_correct'],
                    'last_seen': row['last_seen_at']
                }
            }

        # The user has already seen all the words, but there are no more left for review
        return None


    @staticmethod
    def get_total_words():
        """ Returns the total number of words registered in the system """
        db = get_db()
        return db.execute("SELECT COUNT(*) FROM words").fetchone()[0]


    @staticmethod
    def get_recent_words(userId, qtd):
        """ Returns the last words seen by the user """
        db = get_db()
        rows = db.execute(
            """
            SELECT
                w.id, w.word, w.translation, w.example, w.level, uw.status
            FROM words AS w
            INNER JOIN user_words AS uw ON w.id = uw.word_id
            WHERE uw.user_id = ?
            ORDER BY uw.last_seen_at DESC
            LIMIT ?
            """,
            (userId, qtd)
        ).fetchall()

        if rows:
            words = []
            for row in rows:
                words.append({
                    'words': {
                        'id': row['id'],
                        'word': row['word'],
                        'translation': row['translation'],
                        'example': row['example'],
                        'level': row['level']
                    },
                    'progress': {
                        'status': row['status']
                    }
                })

            return words

        return []

    @staticmethod
    def get_word_details(word):
        """ Search for the word's details in the table """
        db = get_db()

        row = db.execute(
            """
            SELECT id, word, translation, example, level
            FROM words
            WHERE word = ?
            """,
            (word,)
        ).fetchone()

        if row:
            # Returns as a dictionary
            wordDict = dict(row)
            # Get level
            level = wordDict.get('level')

            if level:
                wordDict["level_badge"] = badge_color(level)
                wordDict["level_bg_badge"] = bg_badge_color(level)

            return wordDict

        return None
