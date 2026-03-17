class PlayList:
    def __init__(self, name):
        self.name = name
        self.songs = []

    def add_song(self, song):
        if song not in self.songs:
            self.songs.append(song)
            print(f"Added: {song}")
        else:
            print(f"'{song}' is already in the playlist.")

    def remove_song(self, song):
        if song in self.songs:
            self.songs.remove(song)
            print(f"Removed: {song}")
        else:
            print(f"'{song}' not found in the playlist.")

    def list_songs(self):
        if not self.songs:
            print(f"The playlist '{self.name}' is empty.")
        count = 1
        for i in self.songs:
            print(f"{count} : {i}")
            count += 1


def main():
    playlist_name = input("Enter the name of the playlist: ")
    My_playlist = PlayList(playlist_name)

    while True:
        print("\nOptions: a - Add, r - Remove, l - List, q - Quit")
        choice = input("Choose an option: ").strip().lower()

        if choice == 'a':
            song = input("Enter song name: ").strip()
            My_playlist.add_song(song)
        elif choice == 'r':
            song = input("Enter song to remove: ").strip()
            My_playlist.remove_song(song)
        elif choice == 'l':
            My_playlist.list_songs()
        elif choice == 'q':
            print("Stopping...")
            break
        else:
            print("Invalid option. Please try again.")


main()   


        
