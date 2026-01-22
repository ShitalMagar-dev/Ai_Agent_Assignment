def authenticate():
    print("🔐 TikTok OAuth Authentication\n")

    client_id = input("Client ID: ")
    client_secret = input("Client Secret: ")
    region = input("Region (IN / US): ")

    if client_id != "valid_client" or client_secret != "valid_secret":
        print("\n❌ Invalid client credentials")
        return None, None

    if region not in ["IN", "US"]:
        print("\n❌ Geo restriction (403)")
        return None, None

    permission = input("Grant ads_management permission? (yes/no): ")
    if permission.lower() != "yes":
        print("\n❌ Missing ads permission")
        return None, None

    print("\n✅ OAuth successful\n")
    return "mock_access_token", permission
