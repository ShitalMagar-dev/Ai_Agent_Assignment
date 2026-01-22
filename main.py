from agent.oauth import authenticate
from agent.conversation import run_conversation

def main():
    print("\n🎯 TikTok Chatbot-Driven Ad Campaign Creator\n")
    token, permission = authenticate()
    if not token:
        return
    run_conversation(token, permission)

if __name__ == "__main__":
    main()
