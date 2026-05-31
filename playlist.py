'''
Ellie Meredith
IS 303 - A05

Playlist System
This program is supossed to model a music playlist using object-oriented programming.
The playlist has a collection of song objects and gives methods
for managing and analyzing the collection.

Inputs:
- Song data (title, artist, duration in minutes, genre) hardcoded in main flow

Processes:
- Song class:
    Knows title, artist, duration (minutes), genre
    is_long(): returns True if song is over 5 minutes
    __str__(): returns formatted song info

- Playlist class (contains Song objects):
    add_song(song): adds a Song object to the playlist
    remove_song(title): removes a song by title, returns True or False
    get_total_duration(): returns total duration across all songs
    find_longest(): returns the Song object with the longest duration
    get_by_genre(genre): returns a filtered list of Songs matching the genre
    get_song_count(): returns the number of songs in the playlist
    __str__(): returns the full formatted playlist

Outputs:
- Full playlist display with all songs
- Total duration, song count, longest song
- Genre-filtered results
'''


# -------------------------------------------------------
# Song Class
# -------------------------------------------------------

class Song:
    def __init__(self, title, artist, duration, genre):
        self.title = title
        self.artist = artist
        self.duration = duration    # stored in minutes
        self.genre = genre

    def is_long(self):
        """Return True if the song is longer than 5 minutes."""
        return self.duration > 5

    def __str__(self):
        if self.is_long():
            label = " [long]"
        else:
            label = ""
        return f'"{self.title}" by {self.artist} ({self.duration} min, {self.genre}){label}'


# -------------------------------------------------------
# Playlist Class
# -------------------------------------------------------

class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []

    def add_song(self, song):
        """Add a Song object to the playlist."""
        self.songs.append(song)

    def remove_song(self, title):
        """
        Remove a song by title (case-insensitive).
        Returns True if removed, False if not found.
        """
        for song in self.songs:
            if song.title.lower() == title.lower():
                self.songs.remove(song)
                return True
        return False

    def get_song_count(self):
        """Return the number of songs in the playlist."""
        return len(self.songs)

    def get_total_duration(self):
        """Return total duration of all songs in minutes."""
        total = 0
        for song in self.songs:
            total = total + song.duration
        return total

    def find_longest(self):
        """Return the Song object with the longest duration. Returns None if empty."""
        if len(self.songs) == 0:
            return None
        longest = self.songs[0]
        for song in self.songs:
            if song.duration > longest.duration:
                longest = song
        return longest

    def get_by_genre(self, genre):
        """Return a list of Song objects that match the given genre (case-insensitive)."""
        matches = []
        for song in self.songs:
            if song.genre.lower() == genre.lower():
                matches.append(song)
        return matches

    def __str__(self):
        if len(self.songs) == 0:
            return f"Playlist: {self.name} (empty)"

        lines = f"Playlist: {self.name} ({self.get_song_count()} songs, {self.get_total_duration()} min total)\n"
        lines = lines + "-" * 50 + "\n"
        for song in self.songs:
            lines = lines + f"  - {song}\n"
        return lines


# -------------------------------------------------------
# Main Flow
# -------------------------------------------------------

print("=" * 50)
print("       Playlist System Demo")
print("=" * 50)

# Create playlist
my_playlist = Playlist("Road Trip Mix")

# Add songs
my_playlist.add_song(Song("Blinding Lights", "The Weeknd", 3.5, "Pop"))
my_playlist.add_song(Song("Bohemian Rhapsody", "Queen", 6.0, "Rock"))
my_playlist.add_song(Song("Hotel California", "Eagles", 6.5, "Rock"))
my_playlist.add_song(Song("Levitating", "Dua Lipa", 3.5, "Pop"))
my_playlist.add_song(Song("Stairway to Heaven", "Led Zeppelin", 8.0, "Rock"))
my_playlist.add_song(Song("Bad Guy", "Billie Eilish", 3.5, "Pop"))
my_playlist.add_song(Song("Shape of You", "Ed Sheeran", 4.0, "Pop"))

# Display full playlist
print()
print(my_playlist)

# Longest song
longest = my_playlist.find_longest()
print(f"Longest song: {longest.title} ({longest.duration} min)")

# Genre filter
print()
print("-" * 50)
rock_songs = my_playlist.get_by_genre("Rock")
print(f"Rock songs ({len(rock_songs)}):")
for song in rock_songs:
    print(f"  - {song}")

pop_songs = my_playlist.get_by_genre("Pop")
print(f"\nPop songs ({len(pop_songs)}):")
for song in pop_songs:
    print(f"  - {song}")

# Remove a song
print()
print("-" * 50)
removed = my_playlist.remove_song("Bad Guy")
if removed:
    print("Removed 'Bad Guy' from the playlist.")
else:
    print("Song not found.")

print(f"Updated song count: {my_playlist.get_song_count()}")
print(f"Updated total duration: {my_playlist.get_total_duration()} min")

# Final playlist display
print()
print("-" * 50)
print("Updated playlist:")
print(my_playlist)