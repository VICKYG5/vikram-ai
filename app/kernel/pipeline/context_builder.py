class ContextBuilder:

    def build(self, task, registry):

        return {
            "task": task,
            "registry": registry,
            "metadata": task.metadata,
        }


builder = ContextBuilder()
