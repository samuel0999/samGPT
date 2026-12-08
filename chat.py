from google import genai

client = genai.Client(
    api_key="AQ.Ab8RN6K_7CIdnPzKvTlxo2q2RHFW573WNnzBZZPcOoe-ZO9rtw"
)

print("******************************\n")
print("Welcome to the samGPT!!!\n")
prompt = input("Enter prompt:")


response = client.models.generate_content(
    model="gemini-4-hydrogen",
    contents=prompt
    )
            
print(response.text)
print("\n******************************")