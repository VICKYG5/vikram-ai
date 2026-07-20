from app.kernel.kernel import kernel
from app.kernel.planner import Planner
from app.providers.registry import provider_manager


planner = Planner()


class AIService:

    async def chat(self, prompt: str, session_id="default"):

        task = await planner.plan(
            prompt=prompt,
            session_id=session_id,
        )

        result = await kernel.execute(task)

        if result.success:
            return result.output

        return f"Kernel Error: {result.error}"

    def status(self):
        return provider_manager.status()

    async def health(self):
        return await kernel.health()


ai_service = AIService()
