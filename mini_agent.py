
from langchain_core.tools import tool
from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent
import datetime

@tool
def hesablayici(ifade: str) -> str:
    """Riyazi ifadəni hesablayır. Məsələn: 234 * 567"""
    return str(eval(ifade))

@tool
def saat() -> str:
    """Hazırki tarixi və saatı göstərir."""
    indi = datetime.datetime.now()
    return indi.strftime("%d.%m.%Y %H:%M")

@tool
def fayl_oxu(fayl_adi: str) -> str:
    """Verilən adda faylı oxuyur və içindəkiləri qaytarır."""
    try:
        with open(fayl_adi, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return f"{fayl_adi} adlı fayl tapılmadı."

llm = ChatGroq(
    api_key="GROQ_API_KEY_BURAYA",
    model="llama-3.3-70b-versatile",
    temperature=0.1
)

agent = create_react_agent(llm, tools=[hesablayici, saat, fayl_oxu])
print("Agent hazırdır!")
