def handle_api_error(error):
    code = error.get("error")
    if code == "INVALID_TOKEN":
        print("Invalid token")
    elif code == "MISSING_PERMISSION":
        print("Missing permission")
    elif code == "INVALID_MUSIC":
        print("Invalid music")
    else:
        print("Unknown error")
