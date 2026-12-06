from hash_table import HashTable
from text_utils import load_word_list, load_songs

#Global Constants:
W_TTR = 0.4
W_SENSORY = 0.3
W_RARE =0.3
SENSORY_FULL = 0.10
RARE_FULL = 0.25

#Puts a word list into a hashtable so that checking a word is done in O(1)
def build_table(words):
    table = HashTable()

    for word in words:
        table.insert(word, True) 

    return table


#Compute one song's score and its parts:
def poetic_score(words, sensory_table, common_table):
    total = len(words)

    if total == 0:
        return {"Score": 0, 
                "TTR": 0,
                "Sensory": 0,
                "Rare": 0}
    
    unique = HashTable()
    sensory_count = 0
    rare_count = 0

    for word in words:
        unique.insert(word, True)
        if sensory_table.contains(word):
            sensory_count += 1
        if not common_table.contains(word):
            rare_count += 1

    ttr = unique.size / total
    sensory_density = sensory_count / total
    rare_denisty = rare_count / total
    sensory_score = min(sensory_density/SENSORY_FULL, 1)
    rare_score = min(rare_denisty/ RARE_FULL, 1)

    score = 100 * (W_TTR * ttr + W_SENSORY * sensory_score + W_RARE * rare_score)
     
    poetic_dict = {"Score": score,
                   "TTR": ttr,
                   "Sensory": sensory_density,
                    "Rare": rare_denisty
                   }
    return poetic_dict

# Returns how poetic a song is
def poetic_label(score):
    if score >= 60:
        return "Poetic"
    elif score >= 40 and score < 60:
        return "Somewhat poetic"
    else:
        return "Not poetic"
    

def rank_songs(songs, sensory_table, common_table):
    results = []

    for song in songs:
        result = poetic_score(song["words"], sensory_table, common_table)
        results.append((result["Score"], song["title"], song["album"], result))

    results = sorted(results, key=lambda item: item[0], reverse=True) #lambda -> one line function, when given an item, give back its first element
    return results
