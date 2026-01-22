def validate_inputs(campaign, objective, ad_text):
    if len(campaign) < 3:
        return False, "Campaign name must be at least 3 characters"
    if objective not in ["Traffic", "Conversions"]:
        return False, "Objective must be Traffic or Conversions"
    if len(ad_text) > 100:
        return False, "Ad text exceeds 100 characters"
    return True, None

def validate_music_rule(objective, music_id):
    if objective == "Conversions" and music_id is None:
        return False, "Music is mandatory for Conversion campaigns"
    return True, None
