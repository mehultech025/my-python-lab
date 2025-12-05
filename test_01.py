import json

file_path = r"D:\project\practice_test\social_network_data.json"

try:
    with open(file_path, "r") as f:
        data = json.load(f)      
    print("Data loaded successfully.\n")

    # Step 1: Create ID to Name mapping
    id_to_name = {user["id"]: user["name"] for user in data.get("users", [])}
    id_to_page = {page["id"]: page["name"] for page in data.get("pages", [])}

    print("ID to Name mapping:", id_to_name)
    print("ID to Page mapping:", id_to_page)

    # Step 2: Friends by name
    user_friends_names = {}
    for user in data.get('users', []):
        friends_ids = user.get('friends', [])
        friends_names = [id_to_name.get(fid, "Unknown") for fid in friends_ids]
        user_friends_names[user['name']] = friends_names

    print("Friends mapping (names):")
    for user, friends in user_friends_names.items():
        print(f"  {user} → {friends}")

    # Step 3: Each user's liked pages (names instead of IDs)
    user_liked_pages = {}
    for user in data.get('users', []):
        liked_ids = user.get('liked_pages', [])
        liked_names = [id_to_page.get(pid, "Unknown Page") for pid in liked_ids]
        user_liked_pages[user['name']] = liked_names

    print("\nUser liked pages:")
    for user, pages in user_liked_pages.items():
        print(f"  {user} → {pages}")

    # Step 4: Find the most popular page (liked by most users)
    page_likes_count = {}
    for user in data.get('users', []):
        for pid in user.get('liked_pages', []):
            page_likes_count[pid] = page_likes_count.get(pid, 0) + 1

    most_liked_page_id = max(page_likes_count, key=page_likes_count.get)
    most_liked_page_name = id_to_page[most_liked_page_id]

    print("\nMost liked page:", most_liked_page_name, "with", page_likes_count[most_liked_page_id], "likes")

    

except FileNotFoundError:
    print("File not found.")
