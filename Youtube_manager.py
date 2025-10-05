import json

database = "youtube.json"

def load_data():
    try:
        with open(database, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    
def save_data_helper(videos):
    with open(database, 'w') as file:
        json.dump(videos, file)

def list_of_all_videos(videos):
    if not videos:
        print("\nNo videos found")
        return
    print("\n")
    print("-" * 70)
    for i, video in enumerate(videos, start=1):
        print(f"{i}. {video['name']}, Duration: {video['duration']} ")
    print("-" * 70)

def add_video(videos):
    name = input("Enter video name: ")
    duration = input("Enter video duration: ")
    videos.append({'name': name, 'duration': duration})
    save_data_helper(videos)

def update_video(videos):
    list_of_all_videos(videos)
    index = int(input("\nEnter the video number to update: "))
    if 1 <= index <= len(videos):
        name = input("Enter the new video name: ")
        duration = input("Enter the new video duration: ")
        videos[index-1] = {'name': name, 'duration': duration}
        save_data_helper(videos)
    else:
        print("Invalid video number")

def delete_video(videos):
    list_of_all_videos(videos)
    index = int(input("Enter the video number to delete: "))
    if 1 <= index <= len(videos):
        del videos[index - 1]
        save_data_helper(videos)
    else:
        print("Invalid video number")

def search_video(videos):
    term = input("Enter video name to search: ").lower()
    found = [v for v in videos if term in v['name'].lower()]
    if found:
        list_of_all_videos(found)
    else:
        print("No match found.")


videos = load_data()

def main():
    while True:
        print("\nYoutube manager | Choose an option ")
        print("1. List of all videos")
        print("2. Add a youtube video")
        print("3. Search the youtube video")
        print("4. Update a youtube video")
        print("5. Delete a youtube video")
        print("6. Exit the app")
        choice = int(input("Enter your choice: "))


        match choice:
            case 1:
                list_of_all_videos(videos)
            case 2:
                add_video(videos)
            case 3:
                add_video(videos)
                search_video(videos)
            case 4:
                update_video(videos)
            case 5:
                delete_video(videos)
            case 6:
                break
            case _:
                print("\nInvalid choice")

if __name__ == "__main__":
    main()