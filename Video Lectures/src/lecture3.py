TITLE = "Lecture 3 - Stemming, Lemmatization & Stop Words"
FILENAME = "Lecture 3 - Stemming Lemmatization and Stop Words.mp4"

SLIDES = [
dict(title="Lecture 3: Stemming, Lemmatization & Stop Words",
     bullets=["What stemming is, and why search engines love it",
              "The Porter stemmer: the measure m and the five steps",
              "Snowball (Porter2): a slightly better stemmer",
              "Lemmatization: dictionary + part of speech",
              "Stemming vs lemmatization: which one, when",
              "Stop words in spaCy: viewing, adding and removing"],
     say="Welcome to lecture three. Today we learn how to reduce words to a base form. There are two ways: stemming, which chops letters off, and lemmatization, which uses a dictionary. "
         "We will study the Porter stemmer in detail, including its measure m and its five steps, then the Snowball stemmer, then lemmatization. Then we will answer the most common exam question of all: stemming or lemmatization, which one and when? Finally we finish stop words in spaCy."),

dict(title="Why reduce words to a base form?",
     bullets=["boat, boats, boater, boating - four strings, one idea",
              "Without reduction, a model sees them as four unrelated words",
              "Reducing them gives a smaller vocabulary and better matching"],
     box=("Real-world example", ["You search a university library for 'boating'. A good search engine also returns books containing 'boat' and 'boats' - because it reduced all of them to the same stem.",
                                 "An online store search for 'running shoes' should also find 'run shoe'."]),
     say="Why do we reduce words at all? Look at boat, boats, boater and boating. Four different strings, but basically one idea. Without reduction, a model treats them as four unrelated words, and it has to learn each one separately. "
         "If we reduce them to one base form, the vocabulary gets smaller and matching gets better. "
         "Real world example: you search a university library catalogue for boating. A good search engine also returns books that contain boat or boats, because it reduced all of them to the same stem. "
         "The same is true on an online store. A search for running shoes should also find a product titled run shoe. That is exactly what stemming is for."),

dict(title="Stemming",
     bullets=["Removes prefixes and suffixes to get the root form (the STEM)",
              "A crude method: it chops letters off the end until the stem is reached",
              "Works fairly well, but English has many exceptions",
              "spaCy has NO stemmer - it relies entirely on lemmatization",
              "So for stemming we switch to NLTK: Porter and Snowball stemmers"],
     box=("Careful", ["The slides say 'running', 'ran' and 'runner' share the idea 'run'. Real stemmers only catch running -> run. 'ran' stays 'ran' and 'runner' stays 'runner' - stemmers can't handle irregular forms. Lemmatization can (ran -> run)."]),
     say="Stemming removes prefixes and suffixes from a word to obtain its root form, called the stem. It is a somewhat crude method. It essentially chops letters off the end until the stem is reached. "
         "It works fairly well in most cases, but English has many exceptions where a more sophisticated process is needed. "
         "Important fact: spaCy does not include a stemmer. Its developers chose to rely entirely on lemmatization. So for stemming, we jump over to N L T K, which gives us the Porter stemmer and the Snowball stemmer. "
         "One careful point. The slides say running, ran and runner share the idea run. That's true as an idea. But when I actually ran the Porter stemmer, only running becomes run. Ran stays ran, and runner stays runner, because a stemmer only chops endings and cannot handle irregular forms like ran. A lemmatizer can: the lemma of ran is run. That difference is a great point to make in an exam."),

dict(title="The Porter stemmer",
     bullets=["Developed by Martin Porter in 1980 - one of the most common and effective stemmers",
              "Designed for ENGLISH; works with a set of rules",
              "Five phases (steps) of word reduction, each with its own mapping rules",
              "From each set of rules, only ONE is applied: the one with the LONGEST matching suffix"],
     table=[["Word", "Rules that could match", "Longest suffix wins", "Result"],
            ["caresses", "SSES -> SS  or  S -> (nothing)", "SSES", "caress (not 'caresse' or 'cares')"]],
     colw=[2, 3.8, 2.4, 3.4],
     say="The Porter stemmer was developed by Martin Porter in 1980. It is one of the most common and most effective stemming tools. It focuses specifically on English and uses a set of rules. "
         "The algorithm has five phases of word reduction, and each phase has its own set of mapping rules. "
         "Here is a key detail. Within a set of rules, only one rule is applied, the one with the longest matching suffix. Take caresses. It ends in s s e s, and it also ends in just s. Both rules could match. "
         "But s s e s is the longer suffix, so that rule wins, and s s e s becomes s s. The result is caress. Not cares, and not caresse. Remember this example, it is the textbook one."),

dict(title="Structure of words: the measure m",
     bullets=["Porter sees every word as a pattern of Consonants (C) and Vowels (V)",
              "Any word can be written as  [C] (VC)^m [V]  - e.g. CVCV...C",
              "m = how many VC (vowel-consonant) groups the stem has = roughly how 'long' the stem is",
              "Many rules only fire when m > 0 or m > 1, so very short stems are NOT cut further"],
     table=[["Word", "Pattern", "m"],
            ["tree", "C C V V  ->  [C](VC)^0[V]", "0"],
            ["trouble", "C C V V C C V  ->  one VC group", "1"],
            ["oaten", "V V C V C  ->  two VC groups", "2"]],
     colw=[2, 5, 1],
     say="To decide whether a suffix can be removed, Porter looks at the structure of the word. It sees every word as a pattern of consonants, C, and vowels, V. Any word can be written as an optional consonant group, then some number of vowel consonant pairs, then an optional vowel group. "
         "That number of vowel consonant pairs is called the measure, m. Roughly, m tells us how long the stem is. "
         "For example, tree is consonant consonant vowel vowel. There is no vowel followed by a consonant, so m is zero. Trouble has one vowel consonant group, so m is one. Oaten has two, so m is two. "
         "Why does this matter? Many rules only fire when m is greater than zero, or greater than one. This protects short words. Without this, a word like sing could be chopped to s. The measure says the stem is too short, so leave it alone."),

dict(title="The five steps of the Porter algorithm",
     table=[["Step", "What it handles", "Example"],
            ["1a", "Plural endings: SSES -> SS, IES -> I, S -> ''", "caresses -> caress, ponies -> poni, boats -> boat"],
            ["1b", "Past tense / progressive: EED -> EE; remove ED and ING if the stem has a vowel", "plastered -> plaster, boating -> boat"],
            ["1c", "Final Y -> I when the stem has a vowel", "happy -> happi"],
            ["2", "Long suffixes: ATIONAL -> ATE, TIONAL -> TION ...", "relational -> relate"],
            ["3", "Suffixes like ICATE, ICITI, FUL, NESS", "hopeful -> hope"],
            ["4", "AL, ANCE, ENCE, ER, ABLE, MENT ... when m > 1", "adjustment -> adjust"],
            ["5 (5a, 5b)", "Tidy up: remove final E, reduce double L, based on m", "probate -> probat, controll -> control"]],
     colw=[1.3, 5, 3.6],
     say="Here are the five steps. Step one has three sub steps. Step one a removes plural endings. S S E S becomes S S, I E S becomes I, and a single S is dropped. So caresses becomes caress, ponies becomes p o n i, and boats becomes boat. "
         "Step one b handles past tense and progressive endings. E E D becomes E E, and E D or I N G are removed if the remaining stem contains a vowel. So boating becomes boat. "
         "Step one c turns a final Y into I when the stem has a vowel. Happy becomes h a p p i. "
         "Step two removes long suffixes like A T I O N A L, which becomes A T E. Relational becomes relate. "
         "Step three handles suffixes like I C A T E, F U L and N E S S. Hopeful becomes hope. "
         "Step four removes suffixes like A L, A N C E, E R, A B L E and M E N T, but only when m is greater than one. Adjustment becomes adjust. "
         "Step five tidies up. It removes a final E and reduces a double L, again based on m. "
         "Note: your slide text groups these slightly differently, but the idea is the same: plurals and tenses first, longer suffixes in the middle, tidy up at the end."),

dict(title="Porter: advantages and limitations",
     table=[["Advantages", "Limitations"],
            ["Speed and simplicity - rule-based, handles huge volumes of text", "OVER-STEMMING: non-words like happily -> happili, easily -> easili"],
            ["Great for information retrieval - search engines match different forms of a word", "LANGUAGE SPECIFIC: built for English only"],
            ["", "Ignores meaning: 'meeting' (noun) and 'meeting' (verb) are treated the same"]],
     colw=[5, 5],
     box=("Definition: over-stemming", ["When a stemmer cuts too much and produces a meaningless stem that is not a real word, e.g. 'happily' -> 'happili', 'was' -> 'wa'."]),
     say="Advantages of Porter. It is fast and simple, because it is rule based, so it can process huge volumes of text. And it is very effective for information retrieval: search engines can match different forms of a word. "
         "Limitations. First, over stemming. The algorithm can cut too aggressively, producing stems that are not real words. Happily becomes h a p p i l i, easily becomes e a s i l i, and was becomes w a. "
         "Second, it is language specific. The original algorithm was designed for English only, and won't work on other languages without changes. Roman Urdu? Completely lost. "
         "Third, it ignores meaning. Meeting as a noun, like the meeting was long, and meeting as a verb, like we are meeting today, both become meet. "
         "Learn the definition of over stemming exactly as shown in the box."),

dict(title="Snowball (Porter2) stemmer",
     bullets=["'Snowball' is actually a stemming LANGUAGE, also created by Martin Porter",
              "The algorithm is properly called the 'English Stemmer' or 'Porter2'",
              "A slight improvement over Porter in both logic and speed"],
     table=[["Word", "Porter", "Snowball"],
            ["fairly", "fairli", "fair  (better)"],
            ["generously", "gener", "generous  (better)"],
            ["was", "wa", "was  (better)"],
            ["happily", "happili", "happili  (same)"],
            ["studies", "studi", "studi  (same)"]],
     colw=[3, 3, 3],
     say="The Snowball stemmer. Interesting fact: Snowball is actually the name of a stemming language, also developed by Martin Porter. The algorithm itself is more accurately called the English stemmer, or Porter two. "
         "It offers a slight improvement over the original Porter stemmer, in both logic and speed. "
         "I ran both stemmers on real words. Fairly: Porter gives f a i r l i, Snowball gives fair. Generously: Porter gives g e n e r, Snowball gives generous. Was: Porter gives w a, Snowball leaves it as was. "
         "But it is not perfect. Happily is still h a p p i l i in both, and studies is still s t u d i. So Snowball is better, but it is still a stemmer, still chopping letters without a dictionary."),

dict(title="Lemmatization",
     bullets=["Looks BEYOND word reduction: uses the language's full vocabulary (dictionary) + morphological analysis",
              "Gives the LEMMA: the real dictionary base form",
              "- was -> be,  mice -> mouse,  ran -> run,  better -> good",
              "Uses the PART OF SPEECH from surrounding words:",
              "- 'the meeting was long' -> meeting (noun)    'we are meeting today' -> meet (verb)",
              "Does NOT turn words into synonyms: enormous stays enormous (not 'big'); eighteen stays eighteen",
              "More informative than stemming - which is why spaCy offers ONLY lemmatization"],
     say="Lemmatization goes beyond chopping letters. It considers the language's full vocabulary, like a dictionary, and applies a morphological analysis to each word. The result is the lemma, the real dictionary base form. "
         "The lemma of was is be. The lemma of mice is mouse. The lemma of ran is run. And the lemma of better, as an adjective, is good. A stemmer could never do these, because there are no letters to chop. "
         "Lemmatization also uses the part of speech, which it decides by looking at surrounding words. In, the meeting was long, meeting is a noun, so its lemma stays meeting. In, we are meeting today, it is a verb, so its lemma is meet. "
         "But lemmatization does not replace words with synonyms. Enormous does not become big, and automobile does not become car. Eighteen stays eighteen, it does not become eight. "
         "Because lemmatization is much more informative than stemming, spaCy chose to offer only lemmatization."),

dict(title="Stemming vs lemmatization",
     table=[["Word", "Porter stem", "spaCy lemma"],
            ["studies", "studi", "study"],
            ["running", "run", "run"],
            ["universities", "univers", "university"],
            ["better", "better", "good"],
            ["was", "wa", "be"]],
     colw=[3, 3, 3],
     bullets=["Stemming: chops endings by rules -> FAST, but makes NON-WORDS",
              "Lemmatization: dictionary + part of speech -> SLOWER, but always REAL words"],
     say="Here is the comparison table from your slides. Studies: Porter gives s t u d i, a non word. spaCy's lemma is study. "
         "Running: both give run. Universities: Porter gives u n i v e r s, spaCy gives university. Better: Porter can't change it, there's nothing to chop, so it stays better. spaCy knows the lemma is good. And was: Porter gives w a, spaCy gives be. "
         "The summary line: stemming chops endings using rules, so it is fast, but it creates non words. Lemmatization uses a dictionary and the part of speech, so it is slower, but it always gives real words."),

dict(title="Which one, when?",
     table=[["Use STEMMING when...", "Use LEMMATIZATION when..."],
            ["Speed matters (search engines, huge data)", "Meaning and readability matter"],
            ["Nobody reads the tokens", "Words will be shown to humans"],
            ["You only need related forms grouped", "You have POS tags available"]],
     colw=[5, 5],
     box=("Real-world decisions", ["Library search over 5 million records -> STEMMING (fast, users never see stems).",
                                   "Study chatbot showing 'key terms' to students -> LEMMATIZATION ('study', not 'studi').",
                                   "Roman Urdu (acha, nahi)? Neither tool understands it. From Week 8, transformers bring their own tokenizers."]),
     say="Now the most important decision. Use stemming when speed matters, like a search engine over huge data, when nobody reads the tokens, and when you only need related forms grouped together. "
         "Use lemmatization when meaning and readability matter, when the words will be shown to humans, and when you have part of speech tags available. "
         "Real world decisions. A library search engine over five million records: use stemming. It's fast, and users never see the stems, they only see matching books. "
         "A study chatbot that shows key terms to students: use lemmatization, because a student should see study, not s t u d i. "
         "And for Roman Urdu words like acha or nahi: neither tool understands them. From week eight, transformers will bring their own tokenizers that can handle this."),

dict(title="Stop words in spaCy",
     bullets=["spaCy has a built-in list of about 326 English stop words",
              "Each token has is_stop: True or False",
              "ADD a word: e.g. 'btw' - always in lowercase (words are lowercased before going into the vocab)",
              "REMOVE a word: e.g. 'beyond', or for sentiment: 'not', 'no'",
              "Removing stop words shrinks the vocabulary, but negation removal FLIPS meaning"],
     code=["nlp.Defaults.stop_words.add('btw');   nlp.vocab['btw'].is_stop = True",
           "nlp.Defaults.stop_words.remove('not'); nlp.vocab['not'].is_stop = False"],
     box=("Real world", ["A product-review analyser that drops 'not' reads 'battery not good' as 'battery good' and rates a complaint 5 stars."]),
     say="Stop words in spaCy. spaCy has a built in list of about three hundred and twenty six English stop words. Every token has an attribute called is underscore stop, which is true or false. "
         "You can add a word, like b t w. Always add it in lowercase, because words are lowercased before they go into the vocabulary. You can also remove a word, like beyond, or for a sentiment task, not and no. "
         "The code shows both. You add or remove the word from the default list, and also set the is stop flag on the vocab entry. "
         "Real world: a product review analyser that drops not would read, battery not good, as, battery good, and turn a complaint into a five star review."),

dict(title="Worked scenario: two products, one corpus",
     table=[["Word", "Porter", "Snowball", "Lemma"],
            ["caresses", "caress", "caress", "caress"],
            ["ponies", "poni*", "poni*", "pony"],
            ["happily", "happili*", "happili*", "happily"],
            ["fairly", "fairli*", "fair", "fairly"],
            ["ran", "ran", "ran", "run"],
            ["was", "wa*", "was", "be"],
            ["meeting (noun / verb)", "meet / meet", "meet / meet", "meeting / meet"],
            ["mice", "mice", "mice", "mouse"]],
     colw=[3, 2.2, 2.2, 2.4],
     box=("* = over-stemming (non-word)", ["System A (fast search) -> Porter/Snowball.  System B (readable key terms) -> lemmatization."]),
     say="Let's solve a scenario. A software house builds two products from one library corpus. System A is a fast search engine, System B is a study chatbot showing key terms to students. "
         "First, fill the table. Caresses: caress in all three. Ponies: the stemmers give p o n i, a non word, while the lemma is pony. Happily: stemmers give h a p p i l i, the lemma stays happily. Fairly: Porter gives f a i r l i, Snowball gives fair, and the lemma is fairly. "
         "Ran: stemmers leave ran unchanged, only the lemmatizer knows it is run. Was: Porter gives w a, Snowball leaves was, and the lemma is be. Meeting: both stemmers give meet whether it's a noun or verb, but the lemmatizer gives meeting for the noun and meet for the verb. Mice: only the lemmatizer gives mouse. "
         "The stars mark over stemming. Then the recommendation: System A should use stemming, because it's fast and users never see the stems. System B should use lemmatization, because students need real, readable words."),

dict(title="How to solve ANY stemming / lemmatization scenario",
     bullets=["1. For each word, give stem AND lemma; mark over-stemming (non-words)",
              "2. Point out irregular forms (was, ran, mice, better) - only lemmatization handles them",
              "3. Point out POS-dependent words (meeting, saw) - only lemmatization uses POS",
              "4. Decide using 4 criteria: speed, readability, POS available, irregular forms",
              "5. Mention spaCy = lemmatization only; stemming via NLTK (Porter, Snowball)",
              "6. Mention Roman Urdu: neither tool works"],
     box=("Coming next", ["Lecture 4: POS tagging, Named Entity Recognition, noun chunks, displaCy and rule-based matching."]),
     say="Here's the recipe for any stemming or lemmatization question. One, for every word, give the stem and the lemma, and mark over stemming. "
         "Two, point out irregular forms like was, ran, mice and better, which only lemmatization can handle. Three, point out words whose base form depends on the part of speech, like meeting or saw. "
         "Four, make your decision using four criteria: speed, readability, whether part of speech tags are available, and irregular forms. "
         "Five, mention that spaCy only lemmatizes, so stemming is done with N L T K's Porter or Snowball. And six, mention that neither tool understands Roman Urdu. "
         "Next lecture: part of speech tagging, named entity recognition, noun chunks, displaCy and rule based matching. See you there."),
]
