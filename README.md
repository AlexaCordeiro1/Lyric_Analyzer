1) Poetic Index - How the code will decide if a song is poetic or not:

    - Word Repetition -> How often words repeat
        - Pop choruses usually repeat words over and over, and poems do not.
        - This will be done using TTR (type-token ratio)
        - Calculate unique words / total words. A high number will mean little repetition and thus less poetic.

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