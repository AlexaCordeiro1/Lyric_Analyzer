import re
import os

#Turns lyrics into a list of lowercase words without punctuation
def clean_words(text):

    lower_case = text.lower()
    clean = lower_case.replace("'", "")
    clean = clean.replace("’", "")

    #Scans the text and returns a list of every word in every line 
    words = re.findall(r"[a-z]+", clean)

    return words


#Returns a list of the actual lyric lines, skipping blank lines and labels.
def split_lines(text):

    lines = []

    for line in text.splitlines():
        line = line.strip()

        if line:
            lines.append(line)

    return lines
            
#Reads one word from the word files into a python list and skips blank lines and comments
def load_word_list(path):
    words = []

    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip().lower()
            if line and not line.startswith("#"):
                words.append(line)

    return words

#Goes through the lyrics, opens every song file, and build a list of dictionaries, oner per song.
def load_songs(folder):
    songs = []

    for album in os.listdir(folder):
        album_path = os.path.join(folder, album)

        if not os.path.isdir(album_path):
            continue
        
        for file_name in os.listdir(album_path):
            if not file_name.endswith(".txt"):
                continue

            file_path = os.path.join(album_path, file_name)

            with open(file_path, encoding="utf-8") as f:
                text = f.read()

                song = {"title": file_name[:-4],
                        "album": album,
                        "text": text,
                        "lines": split_lines(text),
                        "words": clean_words(text)}
                
                songs.append(song)

    return songs

