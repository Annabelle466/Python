class Song:
    def __init__(self, title, artist, duration):
        self.title = title
        self.artist = artist
        self.duration = int(duration)

class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []
        
    def add_song(self, song):
        self.songs.append(song)

    def get_total_duration(self):
        total_seconds = sum(song.duration for song in self.songs)
        minutes = total_seconds // 60
        seconds = total_seconds % 60
        print(f"{minutes}:{seconds}")

    def find_by_artist(self, artist):
    
    def print_playlist(self):

    def load_songs(self):
        


def main():
    playlist = Playlist("My Playlist")
    playlist.load_songs("songs.csv")
    playlist.add_song(Song("My Fav Song", "Megabytes", 250))
    playlist.print_playlist()
    playlist.get_total_duration()
    playlist.find_by_artist("Null Pointer")


if __name__ == "__main__":
    main()
