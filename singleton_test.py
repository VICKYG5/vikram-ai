from app.services.ai_service import AIService

a = AIService()
b = AIService()

print("Object A ID :", id(a))
print("Object B ID :", id(b))
print("Same Object :", a is b)
