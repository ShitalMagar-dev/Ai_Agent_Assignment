def validate_music_id(music_id):
    if music_id == "invalid_music":
        return False, "Invalid music ID"
    return True, None

def submit_ad(token, permission, payload):
    if token != "mock_access_token":
        return False, {"error": "INVALID_TOKEN"}
    if permission != "yes":
        return False, {"error": "MISSING_PERMISSION"}
    if payload["creative"]["music_id"] == "invalid_music":
        return False, {"error": "INVALID_MUSIC"}
    return True, {"status": "success"}
