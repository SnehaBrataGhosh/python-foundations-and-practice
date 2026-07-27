# Implement __len__ method in Playlist class returning no. of songs.

# Step 1: Define Playlist class
class Playlist:
    def __init__(self, name, songs):
        # What: Constructor initializes playlist name and list of songs
        # Why: Every playlist needs a name and song collection
        # How it affects variables: sets self.name and self.songs
        self.name = name
        self.songs = songs
        print(f"[__init__] Playlist '{self.name}' created with songs: {self.songs}")

    # Step 2: Implement __len__ method
    def __len__(self):
        # What: Returns the number of songs
        # Why: Enables use of built-in len() on Playlist objects
        # How it affects variables: reads self.songs length, does not modify state
        song_count = len(self.songs)
        print(f"[__len__] Calculating number of songs: {song_count}")
        return song_count

# Step 3: Create a Playlist object
print("Step 3: Creating Playlist object")
my_playlist = Playlist("My Favorites", ["Song1", "Song2", "Song3", "Song4"])

# Step 4: Use len() on Playlist
print("\nStep 4: Using len() on Playlist object")
print(f"Number of songs in '{my_playlist.name}':", len(my_playlist))  # Calls __len__

"""
📖 Paragraph Explanation:
1. __len__ allows custom objects to be compatible with built-in len() function.
2. Dry-run:
   - my_playlist.songs = ["Song1","Song2","Song3","Song4"]
   - len(my_playlist) → triggers my_playlist.__len__()
   - __len__ calculates len(self.songs) → 4
   - print shows: "Number of songs in 'My Favorites': 4"
3. Key learning:
   - Implementing __len__ makes objects behave like standard Python containers
   - Enables seamless integration with Python built-in functions
   - Improves readability and usability of custom classes
"""
