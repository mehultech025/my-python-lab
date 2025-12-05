import json

file_path = r"D:\project\practice_test\people_may_know.json"

with open(file_path, "r") as f:
    data = json.load(f)     
    print("Data loaded successfully.\n")


    # Step 1: Create ID to Name mapping
    id_to_name = {user["id"]: user["name"] for user in data.get("users", [])}
    # print(f"id_to_name: {id_to_name}")  

    # Step 2: Friends by name
    user_friends_names = {}     
    for user in data.get('users', []):
        friends_ids = user.get('friends', [])
        # print(f"friends_ids: {friends_ids}")
        friends_names = [id_to_name.get(fid, "Unknown") for fid in friends_ids]
        # print(f"friends_names: {friends_names}")
        user_friends_names[user['name']] = friends_names        
    # print(f"user_friends_names: {user_friends_names}")

    # Step 3: Each user's friends of friends (excluding direct friends and self)
    from collections import Counter

# Step 3: Each user's friends of friends (excluding direct friends and self), ranked by count
user_friends_of_friends = {}        

for user in data.get('users', []):
    direct_friends_ids = set(user.get('friends', []))
    print(f"direct_friends_ids0: {direct_friends_ids}")
    
    # Counter to track frequency of friends-of-friends
    fof_counter = Counter()
    
    for fid in direct_friends_ids:
        # print(f"uid: {user['id']}, fid: {fid}")
        friend = next((u for u in data['users'] if u['id'] == fid), None)
        # print(f"friend: {friend}")
        # print(f"direct_friends_ids1: {direct_friends_ids}")
        if friend:
            for fof_id in friend.get('friends', []):
                # Exclude self and direct friends
                print(f"fof_id: {fof_id}")
                # print(f"direct_friends_ids2: {direct_friends_ids}")
                if fof_id != user['id'] and fof_id not in direct_friends_ids:
                    # print(f"Adding fof_id: {fof_id}")
                    fof_counter[fof_id] += 1
    print(f"fof_counter: {fof_counter}")
    
                 
    
    # Sort friends-of-friends by frequency (highest first)
    sorted_fof_ids = [fof_id for fof_id, count in fof_counter.most_common()]
    print(f"sorted_fof_ids: {sorted_fof_ids}")
    
    # Convert IDs to names
    friends_of_friends_names = [id_to_name.get(fof_id, "Unknown") for fof_id in sorted_fof_ids]
    user_friends_of_friends[user['name']] = friends_of_friends_names

# Print results
for user, friends in user_friends_of_friends.items():
    print(f" mutual friends of {user} → {friends}")
    # print(f" mutual friends of {user} → {friends}")



    # user_friends_of_friends = {}        
    # for user in data.get('users', []):
    #     direct_friends_ids = set(user.get('friends', []))
    #     print(f"direct_friends_ids: {direct_friends_ids}")
    #     # print(f"type(direct_friends_ids): {type(direct_friends_ids)}")
    #     friends_of_friends_ids = set()
       
        
    #     for fid in direct_friends_ids:
    #         friend = next((u for u in data['users'] if u['id'] == fid), None)
    #         print(f"friend: {friend}")
    #         if friend:
    #             friends_of_friends_ids.update(friend.get('friends', []))
    #     print(f"friends_of_friends_ids: {friends_of_friends_ids}")
        
    #     # Exclude direct friends and self
    #     friends_of_friends_ids.discard(user['id'])
    #     print(f"friends_of_friends_ids after discard self: {friends_of_friends_ids}")
    #     friends_of_friends_ids.difference_update(direct_friends_ids)
    #     print(f"friends_of_friends_ids after discard direct friends: {friends_of_friends_ids}")
        
    #     friends_of_friends_names = [id_to_name.get(fof_id, "Unknown") for fof_id in friends_of_friends_ids]
    #     user_friends_of_friends[user['name']] = friends_of_friends_names
    

    # for user, friends in user_friends_of_friends.items():
    #     print(f" mutual friends of {user} → {friends}")
    

