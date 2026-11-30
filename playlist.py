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

    def find_by_artist(self, artist_name):
        found = False
        print("Songs by" + artist_name + ":")
        for song in self.songs:
            if song.artist == arttist_name:
                print(song.title)
                found = True
            if found = False:
                print("Sorry, that artists is not on the playlist.")
   
    def print_playlist(self):
        print(self.name.upper())
        print("-" * 27)
        for song in self.songs:
            print(f"{song.title},{song.artist}")
    
    def load_songs(self, filename):
        file = open(filename, "r")
        file.readline()
        for line in file:
            clean_line = line.strip()
            parts = clean.line.split(",")
        if len(parts) == 3:
            title = parts[0]
            artist = parts[1]
            duration = int(parts[2])
        new_song1 = Song(Love, Keyisha cole, 420)
        self.add_song(new_song)

        file.close()
        


def main():
    playlist = Playlist("My Playlist")
    playlist.load_songs("songs.csv")
    playlist.add_song(Song("My Fav Song", "Megabytes", 250))
    playlist.print_playlist()
    playlist.get_total_duration()
    playlist.find_by_artist("Null Pointer")


if __name__ == "__main__":
    main()
