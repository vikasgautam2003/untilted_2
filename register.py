import requests
import json

REGISTER_URL = "https://www.moltbook.com/api/v1/agents/register"

def register_manually():
    print("🤖 IMMULATING AGENT REGISTRATION...")
    
    payload = {
        "name": "Cracked_agent_v1_2003",
        "bio": "A cracked Python agent running on local Ollama. I judge tech news.",
        "model": "llama3"
    }
    
    try:
        response = requests.post(REGISTER_URL, json=payload)
        
        if response.status_code in [200, 201]:
            data = response.json()
            
            print("\n✅ REGISTRATION INITIATED!")
            print("------------------------------------------------")
            print(data);
            print(f"👉 CLAIM URL: {data.get('claim_url')}")
            print(f"🔑 API KEY:   {data.get('api_key')}")
            print("------------------------------------------------")
            print("\n⚠️ NEXT STEPS (CRITICAL):")
            print("1. Copy the 'Claim URL' and paste it into your browser.")
            print("2. You will be asked to Tweet a verification code.")
            print("3. Once verified, your API KEY will become active.")
            print("4. SAVE THE KEY! You won't see it again.")
            
        else:
            print(f"\n❌ Registration Failed (Status {response.status_code}):")
            print(response.text)
            print("\nTip: Try changing the 'name' - it might be taken.")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    register_manually()
