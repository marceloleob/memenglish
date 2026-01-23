from datetime import datetime, timedelta
from app import get_db
from app.helpers import badge_color, bg_badge_color, days_since_last_seen


class UserWord:

    def __init__(self, id=None, user_id=None, word_id=None, status=None, times_shown=None, times_correct=None, last_seen_at=None):
        self.id = id
        self.user_id = user_id
        self.word_id = word_id
        self.status = status
        self.times_shown = times_shown
        self.times_correct = times_correct
        self.last_seen_at = last_seen_at


    @staticmethod
    def save_answer(userId, wordId, status):
        """ Creates or updates the flashcard record in the user_words table """
        db = get_db()

        currentTime = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        theyKnows = 1 if status == 'know' else 0

        # Try to find the existing record.
        existing = db.execute(
            "SELECT times_shown, times_correct FROM user_words WHERE user_id = ? AND word_id = ?",
            (userId, wordId)
        ).fetchone()

        try:
            if existing:
                # UPDATE
                newTimesShown = existing['times_shown'] + 1
                newTimesCorrect = existing['times_correct'] + theyKnows

                db.execute(
                    """
                    UPDATE user_words
                    SET status = ?, times_shown = ?, times_correct = ?, last_seen_at = ?
                    WHERE user_id = ?, AND word_id = ?
                    """,
                    (status, newTimesShown, newTimesCorrect, currentTime, userId, wordId)
                )
            else:
                # INSERT
                db.execute(
                    """
                    INSERT INTO user_words (user_id, word_id, status, times_shown, times_correct, last_seen_at)
                    VALUES (?, ?, ?, ?, ?, ?)
                    """,
                    (userId, wordId, status, 1, theyKnows, currentTime)
                )

            db.commit()
            return True

        except Exception as e:
            db.rollback()
            print(f"Error processing flashcard action (UserWord Model): {e}")
            return False


    @staticmethod
    def get_user_words_paginated(userId, page, perPage, orderBy, level, status):
        """ Lists all the words the user has encountered in the game """
        db = get_db()
        offset = (page - 1) * perPage

        # Create WHERE clauses dynamically
        wheres = ["uw.user_id = ?"]
        params = [userId]

        if level:
            wheres.append("w.level = ?")
            params.append(level)

        if status:
            wheres.append("uw.status = ?")
            params.append(status)

        whereSQL = " AND ".join(wheres)

        orderSQL = "uw.last_seen_at DESC"

        if orderBy == "word_asc":
            orderSQL = "w.word ASC"
        if orderBy == "word_desc":
            orderSQL = "w.word DESC"
        if orderBy == "seen_asc":
            orderSQL = "uw.last_seen_at ASC"
        if orderBy == "seen_desc":
            orderSQL = "uw.last_seen_at DESC"
        if orderBy == "random":
            orderSQL = "RANDOM()"

        # Get all words of this user
        rows = db.execute(
            f"""
            SELECT
                w.id AS word_id, w.word, w.translation, w.example, w.level,
                uw.status, uw.times_shown, uw.times_correct, uw.last_seen_at
            FROM user_words AS uw
            JOIN words AS w ON w.id = uw.word_id
            WHERE {whereSQL}
            ORDER BY {orderSQL}
            LIMIT ? OFFSET ?
            """,
            params + [perPage, offset]
        ).fetchall()

        # Get the total number of records (to calculate the number of pages)
        totalRows = db.execute(
            f"""
            SELECT
                COUNT(*)
            FROM user_words AS uw
            JOIN words AS w ON w.id = uw.word_id
            WHERE {whereSQL}
            """,
            params
        ).fetchone()[0]

        words = []
        for row in rows:
            # print(f"DEBUG: COR: {badge_color(row['level'])}")
            words.append({
                'words': {
                    'id': row['word_id'],
                    'word': row['word'],
                    'translation': row['translation'],
                    'example': row['example'],
                    'level': row['level'],
                    'level_badge': badge_color(row['level']),
                    'level_bg_badge': bg_badge_color(row['level'])
                },
                'progress': {
                    'status': row['status'],
                    'last_seen_at': days_since_last_seen(row['last_seen_at'])
                }
            })

        return {
            'words': words,
            'total_items': totalRows,
            'total_pages': (totalRows + perPage - 1) // perPage,
            'current_page': page,
            'per_page': perPage
        }


    @staticmethod
    def get_total_user_words(userId):
        """ Returns the total number of words the user has interacted """
        db = get_db()

        count = db.execute(
            """
            SELECT
                COUNT(*)
            FROM user_words
            WHERE user_id = ?
            """,
            (userId,)
        ).fetchone()[0]

        return count


    @staticmethod
    def get_weekly_new_words(userId):
        """ Returns the total number of words the user interacted with for the first time this week """
        db = get_db()

        sevenDaysAgo = (datetime.now() - timedelta(days=7)).strftime('%Y-%m-%d %H:%M:%S')

        count = db.execute(
            """
            SELECT
                COUNT(*)
            FROM user_words
            WHERE user_id = ?
            AND last_seen_at >= ?
            """,
            (userId, sevenDaysAgo)
        ).fetchone()[0]

        return count


    @staticmethod
    def get_total_by_status(userId, totalUserWords):
        """ Returns the total number of words by status and calculates the percentage of words the user knows """
        db = get_db()

        rows = db.execute(
            """
            SELECT
                status,
            COUNT(*) AS count
            FROM user_words
            WHERE user_id = ?
            GROUP BY status
            """,
            (userId,)
        ).fetchall()

        results = {
            'know': 0,
            'unknown': 0,
            'review': 0,
            'know_percent': 0.0
        }

        for row in rows:
            status = row['status']
            count = row['count']

            if status == 'know':
                results['know'] = count
            elif status == 'unknown':
                results['unknown'] = count
            elif status == 'review':
                results['review'] = count

        # If have words, calcule it
        if totalUserWords > 0 and results['know'] > 0:
            results['know_percent'] = round((results['know'] / totalUserWords) * 100, 1)

        return results


    @staticmethod
    def get_days_streak(userId):
        """ Calculate the sequence of days in which the user saw at least one word """
        db = get_db()

        dates = db.execute(
            """
            SELECT
                DISTINCT STRFTIME('%Y-%m-%d', last_seen_at) AS day
            FROM user_words
            WHERE user_id = ?
            ORDER BY day DESC
            """,
            (userId,)
        ).fetchall()

        if not dates:
            return 0

        today = datetime.now().date()
        currentStreak = 0

        for i, row in enumerate(dates):
            date = datetime.strptime(row['day'], '%Y-%m-%d').date()

            expectedDate = today - timedelta(days=currentStreak)

            if date == expectedDate:
                currentStreak += 1
            elif date < expectedDate:
                # Stop if there are gap
                break

        return currentStreak

