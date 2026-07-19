from app.memory.database import get_connection


class MemoryStore:

    def add_message(self, session_id: str, role: str, message: str):
        conn = get_connection()
        try:
            conn.execute(
                """
                INSERT INTO conversations (
                    session_id,
                    role,
                    message
                )
                VALUES (?, ?, ?)
                """,
                (session_id, role, message),
            )
            conn.commit()
        finally:
            conn.close()

    def get_history(self, session_id: str, limit: int = 20):
        conn = get_connection()
        try:
            rows = conn.execute(
                """
                SELECT role, message
                FROM conversations
                WHERE session_id = ?
                ORDER BY id DESC
                LIMIT ?
                """,
                (session_id, limit),
            ).fetchall()
        finally:
            conn.close()

        rows = list(reversed(rows))

        return [
            {
                "role": row["role"],
                "content": row["message"],
            }
            for row in rows
        ]

    def clear_session(self, session_id: str):
        conn = get_connection()
        try:
            conn.execute(
                """
                DELETE FROM conversations
                WHERE session_id = ?
                """,
                (session_id,),
            )
            conn.commit()
        finally:
            conn.close()

    def list_sessions(self):
        conn = get_connection()
        try:
            rows = conn.execute(
                """
                SELECT DISTINCT session_id
                FROM conversations
                ORDER BY session_id
                """
            ).fetchall()
        finally:
            conn.close()

        return [row["session_id"] for row in rows]

    def stats(self):
        conn = get_connection()
        try:
            row = conn.execute(
                """
                SELECT COUNT(*) AS total_messages,
                       COUNT(DISTINCT session_id) AS total_sessions
                FROM conversations
                """
            ).fetchone()
        finally:
            conn.close()

        return {
            "total_messages": row["total_messages"],
            "total_sessions": row["total_sessions"],
        }


memory_store = MemoryStore()
