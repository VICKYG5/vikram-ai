class Middleware:

    async def before(self, task, context):
        return task

    async def after(self, task, result, context):
        return result


middleware = Middleware()
