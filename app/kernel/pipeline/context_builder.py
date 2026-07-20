from app.kernel.session import sessions
from app.kernel.state import state


class ContextBuilder:

    def build(self,task,registry):

        session=sessions.get(
            task.metadata.get("session_id","default")
        )

        return{
            "task":task,
            "session":session,
            "registry":registry,
            "state":state,
        }


builder=ContextBuilder()
