from app.plugins.base import BasePlugin


class CalculatorPlugin(BasePlugin):

    name = "calculator"
    description = "Solve mathematical expressions"

    async def run(self, expression="", **kwargs):
        try:
            result = eval(expression, {"__builtins__": {}})
            return str(result)
        except Exception as e:
            return f"Calculation Error: {e}"
