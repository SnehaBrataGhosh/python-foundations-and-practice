# Show multiple dunder methods (__str__, __repr__, __len__) in one class.

# Step 1: Define a class Playlist
class Playlist:
    def __init__(self, songs):
        # What: Initialize Playlist with a list of songs
        # Why: Store songs in the object for later operations
        # How it affects variables: sets self.songs as the list of songs
        self.songs = songs
        print(f"[__init__] Playlist created with songs: {self.songs}")

    # Step 2: Define __str__ for human-readable output
    def __str__(self):
        # What: Returns a friendly string when print(object) is called
        # Why: Improves readability for users
        return f"Playlist with {len(self.songs)} songs: {', '.join(self.songs)}"

    # Step 3: Define __repr__ for developer-friendly output
    def __repr__(self):
        # What: Returns unambiguous string, useful for debugging
        return f"Playlist({self.songs!r})"

    # Step 4: Define __len__ to get number of songs
    def __len__(self):
        # What: Allows len(playlist) to return number of songs
        # How it affects variables: simply returns length of self.songs
        return len(self.songs)

# Step 5: Create a Playlist object
print("Step 5: Creating Playlist object")
my_playlist = Playlist(["Song A", "Song B", "Song C", "Song D"])

# Step 6: Demonstrate __str__, __repr__, __len__
print("\nStep 6: Demonstrating dunder methods")
print("Using print(my_playlist) → __str__ called:")
print(my_playlist)            # Calls __str__

print("\nUsing repr(my_playlist) → __repr__ called:")
print(repr(my_playlist))      # Calls __repr__

print("\nUsing len(my_playlist) → __len__ called:")
print("Number of songs:", len(my_playlist))  # Calls __len__

"""
📖 Paragraph Explanation:
1. __str__ is for end-user readable output (friendly format)
2. __repr__ is for developer/debug output (unambiguous, evaluable)
3. __len__ allows using Python’s built-in len() on objects
4. Dry-run:
   - print(my_playlist) → "Playlist with 4 songs: Song A, Song B, Song C, Song D"
   - repr(my_playlist) → "Playlist(['Song A', 'Song B', 'Song C', 'Song D'])"
   - len(my_playlist) → 4
5. Key learning:
   - Dunder methods allow customizing default behaviors of objects
   - Improves usability and integration with Python built-ins
   - Provides both readable and technical views of the object
"""
