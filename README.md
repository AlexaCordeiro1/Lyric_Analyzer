1) The Lyric Analyzer:
    -This project analyzes song lyric and scores each song by how "textbook poetic" it is. It checks tone and allows the user to search for words.
    -It is built with Python, a command line menu and a hash table.
    -I chose 5 songs from Taylor Swift's Folklore and 5 songs fromKendirck Lamar's To Pimp a Butterfly. I picked two very different artists, with two very different styles and lyrics to see how the poetic indexes compare. I chose Kendrick Lamar specifically because he won a Pulitzer prize, which should mean that his music should be quite poetic.

2) Poetic Index - How the code will decide if a song is poetic or not:

    - Word Repetition -> How often words repeat
        - Pop choruses usually repeat words over and over, and poems do not.
        - This will be done using TTR (type-token ratio)
        - Calculate unique words / total words. A high  number will mean little repetition and thus less poetic.

    - Sensory imagery
        - Poetry relies on imagery to inflict emotion in the reader. Language that appeals to the senses helps do this. 
        - To measure this, I used a list of about 300 sensory words that are grouped by sense (data/lexicons/sensory_words.txt): light/darkness, color, sound, touch, taste, smell, and nature imagery.
            - This list of words was generated with AI (Claude) for this project. Ot reflects the AI's and my judgement of words that count as sensory. I reviewd it thoroughly before using it.
        - Sensory denisty will be calculated using the following equation:
            - Sensory density = sensory words / total words.
            - A sensory density of 10% or more counts as full (1.0).
        
    - Rare Vocabulary
        - Poetic writing uses rare words.
        - I will comapre each lyric word against the 3000 most common English words (data/lexicons/common_words.txt). 
        - If the word is not in the list, it counts as rare.
        - The list comes from the public google-10000-english word list, which ranks words by frequency in Google's Trillion Word Corpus.
        - I used AI (Claude) to download the list and keep only the first 3000 words in it.
        - Rare density will be calculated using the following equation: 
                - rare density = rare words / total words
        - A density of 25% or more counts as full marks ( 1.0).

    - Source data:
        - common_words.txt: first 3,000 words of google-10000-english (https://github.com/first20hours/google-10000-english), trimmed  using AI.
        - sensory_words.txt: generated with AI (Claude) for this project and
         reviewed by me.

    - Scaling the features:
        - The three features require different scales. Sensory and rare densities are much smaller because songs usually use a lot of very common words like "I", "the" and "you". If this was not considered, the TTR would most probably dominate the scales, and the score and imagery would barely count toward the poetic index.

3) Project Structure:
    Lyric_Analyzer/
        - data/
            - Lyrics/
                - Folklore - Taylor Swift/     (5 songs, each has one .txt file each)
                - To Pimp a Butterfly - Kendrick Lamar/ (5 songs, each has one .txt file each)
            - lexicons/
                -common_words.txt
                -sensory_words.txt
        - hash_table.py
        - text_utils.py
        - poetic_index.py
        - tone_analyzer.py
        - benchmark.py
        - main.py
        - test_hash_table.py
        - test_analyzer.py
        - README.md

    Code files:
    -hash_table.py : This is my Bootstrap project. I translated my HW06 C Hashtables Class intp python. It contains a DJB2 hashing, linear probing and resizing functions and also includes helper methods and a probe counter for the benchmark.