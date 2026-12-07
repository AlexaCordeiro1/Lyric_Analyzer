from hash_table import HashTable
from text_utils import load_songs, load_word_list
from poetic_index import build_table, rank_songs, poetic_label
from tone_analyzer import load_tone_lexicon, analyze_tone, describe_tone

def load_data():
    songs = load_songs("data/Lyrics")
    sensory = build_table(load_word_list("data/Lexicon/common_words.txt"))
    common = build_table(load_word_list("data/Lexicon/common_words.txt")) 
    tones = load_tone_lexicon("data/Lexicon/tone_lexicon.csv")

    for song in songs:
        counts = HashTable()
        for word in song["words"]:
            counts.increment(word)
        song["counts"] = counts

    return songs, sensory, common, tones

# Lists all songs
def list_songs(songs):
    print("==== Songs ====")
    for i, song in enumerate(songs, 1):
        print(f"{i}. {song['title']} ({song['album']}) - {len(song['words'])} words")

#Shows rankings of songs
def show_rankings(songs, sensory, common):
    ranked = rank_songs(songs, sensory, common)

    print()
    print("==== Poetic Index Ranking ====")
    for i, (score, title, album, result) in enumerate(ranked, 1):
        print(f"{i}. {title} ({album})- {round(score, 1)}-{poetic_label(score)}")
        print(f"     TTR: {round(result['TTR'], 2)}   "
              f"Sensory: {round(result['Sensory'], 3)}   "
              f"Rare: {round(result['Rare'], 3)}")

#Helper that allows user to choose a song
def pick_song(songs):
    list_songs(songs)
    choice = input("Pick a song number: ").strip()

    if not choice.isdigit():
        print("Please type a number")
        return None
    
    number = int(choice)
    if number < 1 or number > len(songs):
        print("There is no song with that number.")
        return None
    
    return songs[number - 1]

# Shows tone for chosen song
def show_tone(songs, tones):
    song = pick_song(songs)

    if song is None:
        return
    
    result = analyze_tone(song["words"], tones)

    print(f"\n Tone of {song['title']} ({song['album']})")
    print(f"   Valence: {round(result['Valence'], 2)} (-1 = sad, +1 = happy)")
    print(f"   Energy: {round(result['Energy'], 2)}  (-1 = calm, +1 = intense)")
    print(f"   Dominant emotion: {result['Dominant']}")
    print(f"   Tone words found: {result['Found']}")
    print(f"   Overall: {describe_tone(result)}")

# Shows the top word in each song
def top_words(songs, common):
    song = pick_song(songs)

    if song is None:
        return
    
    pairs = []
    for word, count in song["counts"].items():
        if not common.contains(word):
            pairs.append((word, count))

    pairs = sorted(pairs, key=lambda p: p[1], reverse=True)

    print(f"\n==== Top words in {song['title']} (common words hidden) ====")
    if len(pairs) == 0:
        print(  "No uncommon words found")
    for i, (word, count) in enumerate(pairs[:10], 1):
        print(f"   {i}. {word} - {count}")

#Seacrhes every song for a word
def search_word(songs):
    word = input("Word to search: ").strip().lower()
    total = 0

    print(f"\n==== Results for '{word}' ====")
    for song in songs:
        count = song["counts"].lookup(word)
        if count != -1:
            print(f"    {song['title']} ({song['album']}) - {count} times")
            total += count

    if total == 0:
        print("     Not found in any song.")
    else:
        print(f"    Total: {total} times")


def main():
    songs, sensory, common, tones = load_data()

    print( "Welcome to Lyricist! A Poetic Analyzer for your favorite songs and artists.")
    print(f"Loaded {len(songs)} songs.")

    while True:
        print()
        print("==== MENU ====")
        print("1. List Songs")
        print("2. Search a word")
        print("3. Poetic Ranking")
        print("4. Tone of a Song")
        print("5. Top words in a song")
        print("0. Quit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            list_songs(songs)
        elif choice == "2":
            search_word(songs)
        elif choice == "3":
            show_rankings(songs, sensory, common)
        elif choice == "4":
            show_tone(songs, tones)
        elif choice == "5":
            top_words(songs, common)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please type a number from the menu.")

if __name__ == "__main__":
    main()
        
        