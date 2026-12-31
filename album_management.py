class Album:
    def __init__(self, album_name, number_of_songs, album_artist):
        self.album_name = album_name
        self.number_of_songs = number_of_songs
        self.album_artist = album_artist

    def __str__(self):
        return f"({self.album_name}, {self.album_artist}, {self.number_of_songs})"


albums1 = []
albums1.append(Album("Dawn", 12, "Yebba"))
albums1.append(Album("Larger Than Life", 14, "Brent Faiyaz"))
albums1.append(Album("Painted", 19, "Lucky Daye"))
albums1.append(Album("Faith", 15, "Faith Evans"))
albums1.append(Album("Daydream", 12, "Mariah Carey"))

print("\nOriginal albums1 list:")
for album in albums1:
    print(album)
albums1.sort(key=lambda album: album.number_of_songs)
print("\nAlbums sorted by number of songs:")
for album in albums1:
    print(album)
albums1[0], albums1[1] = albums1[1], albums1[0]
print("\nAlbums1 after swapping the first two albums:")
for album in albums1:
    print(album)

albums2 = []
albums2.append(Album("The Heat", 12, "Tony Braxton"))
albums2.append(Album("Chasing Summer", 14, "SiR"))
albums2.append(Album("Journals", 15, "Justin Bieber"))
albums2.append(Album("Marigold", 9, "Alex Isley"))
albums2.append(Album("Ntsako", 22, "Kelvin Momo"))

print("\nOriginal albums2 list:")
for album in albums2:
    print(album)

albums2.extend(albums1)
albums2.append(Album("Dark Side of the Moon", 9, "Pink Floyd"))
albums2.append(Album("Oops!...I Did It Again", 16, "Britney Spears"))

albums2.sort(key=lambda album: album.album_name)
print("\nAlbums2 sorted alphabetically:")
for album in albums2:
    print(album)
for index, album in enumerate(albums2):
    if album.album_name == "Dark Side of the Moon":
        print("\nDark Side of the Moon was found at index:", index)
        break
