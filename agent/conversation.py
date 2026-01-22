from agent.validator import validate_inputs, validate_music_rule
from agent.tiktok_api import validate_music_id, submit_ad
from agent.error_handler import handle_api_error

def run_conversation(token, permission):
    campaign = input("Campaign Name: ")
    objective = input("Objective (Traffic / Conversions): ")
    ad_text = input("Ad Text (max 100 chars): ")
    cta = input("CTA: ")

    valid, error = validate_inputs(campaign, objective, ad_text)
    if not valid:
        print(error)
        return

    print("\nMusic Options:\n1. Existing Music ID\n2. Upload Custom Music\n3. No Music")
    choice = input("Choose (1/2/3): ")
    music_id = None

    if choice == "1":
        music_id = input("Enter Music ID: ")
        valid, error = validate_music_id(music_id)
        if not valid:
            print(error)
            return
    elif choice == "2":
        music_id = "custom_music_001"
    elif choice == "3":
        music_id = None

    valid, error = validate_music_rule(objective, music_id)
    if not valid:
        print(error)
        return

    payload = {
        "campaign_name": campaign,
        "objective": objective,
        "creative": {
            "text": ad_text,
            "cta": cta,
            "music_id": music_id
        }
    }

    success, response = submit_ad(token, permission, payload)
    if not success:
        handle_api_error(response)
    else:
        print("\n✅ Ad Submitted Successfully")
        print(payload)
