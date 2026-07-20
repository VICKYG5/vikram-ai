from __future__ import annotations


class Middleware:

    async def before(self, task, context):
        return task

    async def after(self, task, result, context):
        return result


class MiddlewareStack:

    def __init__(self):
        self.stack=[]

    def add(self,middleware):
        self.stack.append(middleware)

    async def before(self,task,context):
        for m in self.stack:
            task=await m.before(task,context)
        return task

    async def after(self,task,result,context):
        for m in reversed(self.stack):
            result=await m.after(task,result,context)
        return result


middleware=MiddlewareStack()
