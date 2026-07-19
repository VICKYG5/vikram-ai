class MemorySummary:

    def build(self, history, keep_last=10):

        if len(history) <= keep_last:
            return history

        old = history[:-keep_last]
        recent = history[-keep_last:]

        summary = []

        for msg in old:
            summary.append(
                f"{msg['role']}: {msg['content']}"
            )

        return [
            {
                "role": "system",
                "content":
                "Conversation Summary:\n"
                + "\n".join(summary)
            }
        ] + recent


memory_summary = MemorySummary()
