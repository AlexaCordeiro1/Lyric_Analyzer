from hash_table import HashTable

def load_tone_lexicon(path):
    table = HashTable()

    with open(path, encoding="utf-8")as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or line.startswith("word,"):
                continue
            word, emotion, valence, energy = line.split(",")
            table.insert(word, (emotion, float(valence), float(energy)))
    
    return table


def analyze_tone(words, tone_table):
    found = 0
    valence_total = 0
    energy_total = 0
    emotion_counts = HashTable()

    for word in words:
        entry = tone_table.lookup(word)
        if entry == -1:
            continue

        emotion, valence, energy = entry

        found += 1
        valence_total = valence_total + valence
        energy_total = energy_total + energy

        emotion_counts.increment(emotion)
    
    if found == 0:
        return {"Valence" : 0,
                "Energy" : 0,
                "Dominant" : "Neutral",
                "Found" : 0}
    
    dom_emotion = "Neutral"
    best_count = 0

    for emotion, count in emotion_counts.items():
        if count > best_count:
            best_count = count
            dom_emotion = emotion

    return {"Valence" : valence_total / found,
                "Energy" : energy_total / found,
                "Dominant" : dom_emotion,
                "Found" : found}


def describe_tone(result):
    if result["Valence"] > 0.15:
       mood = "positive"
    elif result["Valence"] < -0.15:
       mood = "negative"
    else:
       mood = "mixed"

    if result["Energy"] > 0.15:
        pace = "intense"
    elif result["Energy"] < -0.15:
        pace = "calm"
    else:
        pace = "steady"

    return mood + ", " + pace

