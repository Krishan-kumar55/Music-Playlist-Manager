class SongNode:
    def __init__(self, title, artist):
        self.title = title
        self.artist = artist
        self.next = None

class Playlist:
    def __init__(self):
        self.head = None

    # 1. Add song to the end (Append)
    def add_song(self, title, artist):
        new_song = SongNode(title, artist)
        if self.head is None:
            self.head = new_song
            print(f"Added: '{title}' by {artist}")
            return
        
        curr = self.head
        while curr.next is not None:
            curr = curr.next
        curr.next = new_song
        print(f"Added: '{title}' by {artist}")

    # 2. Play next song / Remove from start (Delete Head)
    def play_next(self):
        if self.head is None:
            print("Playlist is empty! Nothing to play.")
            return
        
        played_song = self.head
        self.head = self.head.next
        print(f"Now Playing: '{played_song.title}' by {played_song.artist}")

    # 3. Remove a specific song by title (Delete Node)
    def remove_song(self, title):
        if self.head is None:
            print("Playlist is empty.")
            return

        # If the song to delete is the first song
        if self.head.title.lower() == title.lower():
            self.head = self.head.next
            print(f"Removed '{title}' from playlist.")
            return

        # Search for the song in the rest of the list
        curr = self.head
        while curr.next is not None:
            if curr.next.title.lower() == title.lower():
                curr.next = curr.next.next
                print(f"Removed '{title}' from playlist.")
                return
            curr = curr.next
        print(f"Song '{title}' not found.")

    # 4. Reverse the playlist order (Your previous function!)
    def reverse_playlist(self):
        prev = None
        curr = self.head
        while curr is not None:
            next_song = curr.next
            curr.next = prev
            prev = curr
            curr = next_song
        self.head = prev
        print("Playlist order reversed!")

    # 5. Show all songs (Traversal)
    def show_playlist(self):
        if self.head is None:
            print("\n[Playlist is empty]")
            return
        
        print("\n--- Current Playlist ---")
        curr = self.head
        position = 1
        while curr is not None:
            print(f"{position}. {curr.title} - {curr.artist}")
            curr = curr.next
            position += 1
        print("------------------------")

# Interactive Menu to test the code
if __name__ == "__main__":
    my_playlist = Playlist()

    while True:
        print("\n1. Add Song | 2. Play Next | 3. Remove Song | 4. Reverse | 5. Show | 6. Exit")
        choice = input("Choose an option (1-6): ")

        if choice == "1":
            t = input("Enter song title: ")
            a = input("Enter artist name: ")
            my_playlist.add_song(t, a)
        elif choice == "2":
            my_playlist.play_next()
        elif choice == "3":
            t = input("Enter song title to remove: ")
            my_playlist.remove_song(t)
        elif choice == "4":
            my_playlist.reverse_playlist()
        elif choice == "5":
            my_playlist.show_playlist()
        elif choice == "6":
            print("Exiting Playlist Manager.")
            break
        else:
            print("Invalid choice. Try again.")
