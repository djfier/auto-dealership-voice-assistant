from services.llm_service import get_llm

llm = get_llm()
print(llm.invoke("Say hello"))
