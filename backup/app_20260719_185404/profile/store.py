from app.memory.database import get_connection


class ProfileStore:

    def set(self, session_id: str, key: str, value: str):
        conn = get_connection()
        try:
            conn.execute(
                """
                INSERT INTO user_profile(session_id, profile_key, profile_value)
                VALUES (?, ?, ?)
                ON CONFLICT(session_id, profile_key)
                DO UPDATE SET
                    profile_value=excluded.profile_value,
                    updated_at=CURRENT_TIMESTAMP
                """,
                (session_id, key, value),
            )
            conn.commit()
        finally:
            conn.close()

    def get(self, session_id: str, key: str):
        conn = get_connection()
        try:
            row = conn.execute(
                """
                SELECT profile_value
                FROM user_profile
                WHERE session_id=? AND profile_key=?
                """,
                (session_id, key),
            ).fetchone()

            if row:
                return row["profile_value"]

            return None
        finally:
            conn.close()

    def all(self, session_id: str):
        conn = get_connection()
        try:
            rows = conn.execute(
                """
                SELECT profile_key, profile_value
                FROM user_profile
                WHERE session_id=?
                ORDER BY profile_key
                """,
                (session_id,),
            ).fetchall()

            return {
                row["profile_key"]: row["profile_value"]
                for row in rows
            }
        finally:
            conn.close()


profile_store = ProfileStore()
