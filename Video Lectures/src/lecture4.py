TITLE = "Lecture 4 - POS Tagging, NER, Noun Chunks & Rule-Based Matching"
FILENAME = "Lecture 4 - POS NER and Rule-Based Matching.mp4"

ART = "Tesla announced on 20 July 2026 that it will invest $6 million in a solar-power plant near Muzaffarabad."

SLIDES = [
dict(title="Lecture 4: POS, NER & Rule-Based Matching",
     bullets=["Token attributes: text, lemma, POS, tag, shape, is_alpha, is_stop",
              "Part-of-speech tagging: coarse vs fine-grained tags",
              "Dependency parsing and displaCy",
              "Named Entity Recognition: the 18 labels, and fixing missed entities",
              "Noun chunks",
              "Rule-based matching: Matcher and PhraseMatcher"],
     say="Welcome to lecture four. So far we have split text into tokens and reduced words to base forms. Today we add real linguistic knowledge. "
         "We will look at token attributes, part of speech tagging with coarse and fine grained tags, dependency parsing and the displaCy visualizer, named entity recognition with all its labels, noun chunks, and finally rule based matching with the Matcher and the PhraseMatcher. "
         "Throughout this lecture we'll use a running example: a company that monitors news about solar energy investments."),

dict(title="Running example: a news-monitoring company",
     code=['"Tesla announced on 20 July 2026 that it will invest $6 million in a',
           ' solar-power plant near Muzaffarabad, while the Pakistani government',
           ' plans a second solar power project along the Indus River."'],
     box=("The business problem", ["An energy consultancy reads thousands of articles a day. It wants to know: WHO is investing (organisations), WHERE (places), HOW MUCH (money), WHEN (dates) - and every mention of 'solar power', however it is spelled.",
                                   "POS tags, NER and the Matcher answer exactly these questions."]),
     say="Here's our running example. An energy consultancy reads thousands of news articles every day. A typical sentence: Tesla announced on twenty July twenty twenty six that it will invest six million dollars in a solar power plant near Muzaffarabad, while the Pakistani government plans a second solar power project along the Indus River. "
         "The consultancy wants to know who is investing, that's organisations; where, that's places; how much, that's money; and when, that's dates. It also wants every mention of solar power, however it is spelled. "
         "Part of speech tags, named entity recognition and the Matcher answer exactly these questions. Everything I show you in this lecture, I checked by running spaCy's small English model on this text."),

dict(title="Token attributes",
     table=[["Attribute", "Meaning", "For 'Tesla'"],
            ["text", "the original word", "Tesla"],
            ["lemma_", "base form", "Tesla"],
            ["pos_", "simple (coarse) part of speech", "PROPN (proper noun)"],
            ["tag_", "detailed (fine-grained) part of speech", "NNP (proper noun, singular)"],
            ["shape_", "pattern of capitals, letters, digits", "Xxxxx"],
            ["is_alpha", "letters only?", "True"],
            ["is_stop", "is it a stop word?", "False"]],
     colw=[2, 4.5, 3.5],
     box=("Note", ["Internally spaCy stores tags as integer HASH values (pos, tag). The underscore versions (pos_, tag_) give readable text via the Vocab."]),
     say="Every token in a spaCy Doc carries many attributes. Text is the original word. Lemma underscore is the base form. P O S underscore is the coarse part of speech, for Tesla it is PROPN, a proper noun. "
         "Tag underscore is the fine grained part of speech, N N P, a singular proper noun. Shape underscore shows the pattern of capitals and letters: capital X followed by small x's, for a capitalised word. "
         "Is alpha tells us if the token is made of letters only, and is stop tells us if it's a stop word. "
         "Inside spaCy, tags are stored as integer hash values for speed. The versions with an underscore convert them back into readable text using the vocab."),

dict(title="Part-of-speech (POS) tagging",
     bullets=["After tokenization, each token gets a part of speech - this needs STATISTICAL modelling (machine learning)",
              "spaCy predicts the role of a word from context: a word after 'the' is usually a noun",
              "The same word can play different roles - context decides:",
              "- 'the wind blows' (NOUN) vs 'wind the clock' (VERB)",
              "- 'I read books on NLP' -> present tense;  'I read a book on NLP' -> past tense (present would be 'I am reading a book')",
              "COARSE tags = broad class (NOUN, VERB, ADJ)",
              "FINE-GRAINED tags = more detail (NNS plural noun, VBD past-tense verb, JJS superlative)"],
     say="Part of speech tagging gives every token a grammatical role, like noun, verb or adjective. This is not a simple dictionary lookup. It needs statistical modelling, so spaCy uses machine learning to predict the role from context. For example, a word that follows the is usually a noun. "
         "The same word can play different roles. In, the wind blows, wind is a noun. In, wind the clock, it's a verb. "
         "The famous example from the notebooks is read. In, I read books on N L P, spaCy guesses present tense. In, I read a book on N L P, it guesses past tense, because in the present you would normally say, I am reading a book. The single word a changed the prediction! "
         "There are two levels of tag. Coarse tags give the broad class, like noun, verb or adjective. Fine grained tags give more detail, like plural noun, past tense verb, or superlative adjective."),

dict(title="Coarse-grained POS tags",
     table=[["Tag", "Meaning", "Examples", "Tag", "Meaning", "Examples"],
            ["ADJ", "adjective", "big, old, first", "NUM", "numeral", "1, 2017, one"],
            ["ADP", "adposition", "in, to, during", "PART", "particle", "'s, not"],
            ["ADV", "adverb", "very, tomorrow", "PRON", "pronoun", "I, you, she"],
            ["AUX", "auxiliary verb", "is, has, will", "PROPN", "proper noun", "Mary, London"],
            ["CCONJ", "coord. conjunction", "and, or, but", "PUNCT", "punctuation", ". , ( ) ?"],
            ["DET", "determiner", "a, an, the", "SCONJ", "subord. conjunction", "if, while, that"],
            ["INTJ", "interjection", "ouch, hello", "SYM", "symbol", "$, %, +, :)"],
            ["NOUN", "noun", "girl, cat, tree", "VERB", "verb", "run, eat, ate"]],
     colw=[1.2, 2.2, 2.1, 1.2, 2.2, 2.1],
     bullets=["Also: X = other (gibberish),  SPACE = extra spaces"],
     say="Here are the coarse grained tags you need to know. ADJ is adjective, like big or first. ADP is an adposition, which in English means a preposition, like in, to or during. ADV is adverb, like very or tomorrow. AUX is an auxiliary verb, like is, has or will. "
         "C CONJ is a coordinating conjunction: and, or, but. DET is a determiner: a, an, the. INTJ is an interjection, like ouch or hello. NOUN is a common noun. "
         "NUM is a numeral. PART is a particle, like apostrophe s or not. PRON is a pronoun. PROPN is a proper noun, a name like Mary or London. PUNCT is punctuation. S CONJ is a subordinating conjunction, like if, while or that. SYM is a symbol, like dollar or percent, and even a smiley. VERB is a verb. "
         "Finally, X means other, like random gibberish, and SPACE is for extra spaces."),

dict(title="Fine-grained tags - and our article",
     table=[["Fine tag", "Meaning", "Example"],
            ["NN / NNS", "noun singular / plural", "cat / cats"],
            ["NNP", "proper noun, singular", "Tesla"],
            ["JJ / JJR / JJS", "adjective / comparative / superlative", "good / better / best"],
            ["VB / VBD / VBG / VBZ", "verb base / past / -ing / 3rd-person present", "eat / ate / eating / eats"],
            ["RB", "adverb", "quickly"],
            ["IN", "preposition / subordinating conj.", "in a box"]],
     colw=[3, 4.5, 3],
     code=["Tesla PROPN/NNP   announced VERB/VBD   invest VERB/VB   $ SYM/$",
           "Pakistani ADJ/JJ   second ADJ/JJ   plans VERB/VBZ   while SCONJ/IN"],
     say="Fine grained tags add detail. N N is a singular noun and N N S is plural. N N P is a singular proper noun. J J is an adjective, J J R comparative, and J J S superlative: good, better, best. "
         "V B is the base verb, V B D past tense, V B G the i n g form, and V B Z third person present, like eats. R B is an adverb, and I N is a preposition or subordinating conjunction. "
         "Here is what spaCy actually produced for our article. Tesla is PROPN, N N P. Announced is VERB, V B D, past tense. Invest is VERB, V B, base form, because it follows will. The dollar sign is SYM. "
         "Pakistani is tagged as an adjective, J J, because it describes government. Second is also an adjective here. Plans is a verb, V B Z. And while is a subordinating conjunction."),

dict(title="Dependency parsing and displaCy",
     bullets=["A dependency parse shows how words are connected: which word depends on which, with a label on each arrow (e.g. nsubj = subject, dobj = object)",
              "displaCy = spaCy's built-in visualizer",
              "- style='dep' draws the dependency tree",
              "- style='ent' highlights named entities in colour",
              "Options: compact mode, colours, background, font, distance between words",
              "Outside a notebook, displacy.serve() shows the picture as a web page in your browser",
              "spaCy can also COUNT how often each POS tag, fine tag or dependency label appears (doc.count_by)"],
     box=("Real world", ["A chatbot reading 'Book a flight from Lahore to Dubai' uses the parse to know Lahore is the origin and Dubai the destination - the words 'from' and 'to' attach to different places."]),
     say="The parser builds a dependency parse. It shows how words in a sentence are connected, which word depends on which, with a label on each arrow, such as n subj for the subject, or d obj for the direct object. "
         "To see it, spaCy has a built in visualizer called displaCy. With style equals dep, it draws the dependency tree. With style equals ent, it highlights the named entities in colour. "
         "You can change options like compact mode, colours, background, font and distance between words. Outside a Jupyter notebook, displacy serve shows the picture as a web page in your browser. "
         "spaCy can also count how often each part of speech tag, fine tag or dependency label appears in a Doc, using count by. "
         "Real world: a travel chatbot reading, book a flight from Lahore to Dubai, uses the parse to know Lahore is the origin and Dubai the destination, because from and to attach to different places."),

dict(title="Named Entity Recognition (NER)",
     bullets=["Finds spans of text that name real-world things and gives each a LABEL",
              "Entities can span several tokens: 'Hong Kong' (2), '$6 million' (3), 'the Indus River' (3)",
              "Each entity has: text, label, start/end token positions, start/end character positions",
              "Entities come from the NER component; it is a machine-learning model, so it can make mistakes"],
     code=["Tesla -> ORG        20 July 2026 -> DATE     $6 million -> MONEY",
           "Muzaffarabad -> GPE  Pakistani -> NORP       second -> ORDINAL",
           "the Indus River -> LOC   four hours -> TIME   Asia -> LOC"],
     say="Named entity recognition adds another layer of context. It finds spans of text that name real world things, like people, organisations, places, dates and money, and gives each one a label. "
         "Entities can span several tokens. Hong Kong is two tokens. Six million dollars is three tokens: dollar, six and million. The Indus River is three tokens. "
         "Each entity has its text, its label, and start and end positions, both in tokens and in characters. "
         "Here is what spaCy found in our article. Tesla, O R G. Twenty July twenty twenty six, DATE. Six million dollars, MONEY. Muzaffarabad, G P E. Pakistani, N O R P, a nationality. Second, ORDINAL. The Indus River, L O C. Four hours, TIME, and Asia, L O C. "
         "This is exactly what the consultancy needs: who, where, how much and when."),

dict(title="The NER labels",
     table=[["Label", "Meaning", "Example", "Label", "Meaning", "Example"],
            ["PERSON", "people, incl. fictional", "Fred Flintstone", "LANGUAGE", "named language", "English"],
            ["NORP", "nationality, religious/political group", "Pakistani, Republican", "DATE", "absolute/relative dates", "20 July 1969, next May"],
            ["FAC", "buildings, airports, bridges", "Logan Airport", "TIME", "smaller than a day", "four hours"],
            ["ORG", "companies, agencies, institutions", "Microsoft, FBI", "PERCENT", "percentage", "eighty percent"],
            ["GPE", "countries, cities, states", "Pakistan, Chicago", "MONEY", "money amounts", "$6 million"],
            ["LOC", "non-GPE: mountains, water", "Europe, Indus River", "QUANTITY", "weight, distance", "55 kg"],
            ["PRODUCT", "objects, vehicles, foods", "Formula 1", "ORDINAL", "first, second", "9th"],
            ["EVENT", "hurricanes, wars, sports", "Olympic Games", "CARDINAL", "other numbers", "2, Fifty-two"],
            ["WORK_OF_ART", "books, songs", "The Mona Lisa", "LAW", "named laws", "Roe v. Wade"]],
     colw=[1.9, 2.6, 2.2, 1.7, 2.1, 2],
     say="Here are all eighteen labels. Person: people, including fictional ones. N O R P: nationalities, religious or political groups, like Pakistani. FAC: facilities like buildings, airports and bridges. O R G: companies, agencies and institutions. "
         "G P E: geopolitical entities, meaning countries, cities and states. L O C: other locations, like mountains, rivers and continents. Notice the difference: Muzaffarabad is a city, so G P E. The Indus River is not a political area, so L O C. "
         "Product: objects, vehicles and foods. Event: named hurricanes, wars and sports events. Work of art: titles of books and songs. Law: named legal documents. Language: any named language. "
         "Date, for dates and periods. Time, for anything smaller than a day. Percent, money and quantity. Ordinal, like first and second. And cardinal, for numbers that don't fit any other type."),

dict(title="When the model misses an entity",
     bullets=["NER is a statistical model - it may miss entities, e.g. not recognising 'Tesla' as a company in some texts",
              "Fix 1: create a Span by hand with a label and add it to doc.ents",
              "Fix 2: tag EVERY occurrence automatically with a PhraseMatcher, then add the matches as ORG spans",
              "(Old spaCy versions had a known bug: some line breaks were tagged as GPE)"],
     code=["ORG = doc.vocab.strings['ORG']",
           "new_ent = Span(doc, 0, 1, label=ORG)     # token 0 = 'Tesla'",
           "doc.ents = list(doc.ents) + [new_ent]"],
     box=("Real world", ["A bank's news monitor must never miss 'Meezan' or 'HBL' as an organisation. A PhraseMatcher with a list of all bank names guarantees it, whatever the model predicts."]),
     say="NER is a statistical model, so it can make mistakes. In the course notebook, spaCy did not recognise Tesla as a company in one sentence. What can we do? "
         "Fix one: create a Span by hand. A Span from token zero to token one, with the label O R G, and add it to the doc's entities. "
         "Fix two, which scales better: use a PhraseMatcher to find every occurrence of the name in the text, and add each match as an O R G span. That way every Tesla in every article gets labelled. "
         "As a side note, old versions of spaCy had a known bug where some line breaks were tagged as G P E. "
         "Real world: a bank's news monitor must never miss Meezan or H B L as an organisation. A PhraseMatcher with the full list of bank names guarantees it, whatever the model predicts."),

dict(title="Noun chunks",
     bullets=["Base noun phrases: a noun plus the words describing it - 'a solar-power plant', 'the Pakistani government'",
              "Cannot be nested or overlap; no prepositional phrases or relative clauses",
              "Each chunk has: a ROOT (the main noun), the root's dependency label, and the root's HEAD word",
              "Noun chunks come from the PARSER (entities come from NER); like sentences, they are a generator"],
     table=[["Noun chunk", "Root"],
            ["a solar-power plant", "plant"],
            ["the Pakistani government", "government"],
            ["a second solar power project", "project"],
            ["the Indus River", "River"]],
     colw=[5, 3],
     say="Noun chunks are base noun phrases: a noun plus the words that describe it. For example, a solar power plant, or the Pakistani government. "
         "They cannot be nested or overlap, and they don't include prepositional phrases or relative clauses. "
         "Each chunk has a root, which is the main noun that links it to the rest of the sentence, the root's dependency label, and the root's head word. "
         "Important difference: noun chunks come from the parser, while entities come from the N E R component. And just like sentences, noun chunks are produced by a generator. "
         "In our article, spaCy found: a solar power plant, with root plant; the Pakistani government, with root government; a second solar power project, with root project; and the Indus River, with root River."),

dict(title="Rule-based matching: the Matcher",
     bullets=["Find phrases that follow patterns WE define - like a super-powered regex that understands tokens",
              "A pattern is a list of dicts, one per token; it can check text AND annotations (POS, lemma ...)",
              "Several patterns can share one name; each match returns (match_id, start, end)"],
     code=["p1 = [{'LOWER': 'solarpower'}]                                  # solarpower",
           "p2 = [{'LOWER': 'solar'}, {'LOWER': 'power'}]                   # solar power",
           "p3 = [{'LOWER': 'solar'}, {'IS_PUNCT': True}, {'LOWER': 'power'}] # solar-power",
           "matcher.add('SolarPower', [p1, p2, p3])",
           "matches = matcher(doc)   # [(hash('SolarPower'), start, end), ...]"],
     box=("Note", ["Single spaces are not tokens, so 'solar power' is just two tokens - no punctuation in between. LOWER makes 'Solar Power' match too."]),
     say="Sometimes we want to find phrases that follow patterns we define ourselves. spaCy's Matcher is like a super powered regex that understands tokens. "
         "A pattern is a list of dictionaries, one dictionary per token. Each dictionary can check the token's text and its annotations, like part of speech or lemma. Several patterns can share one name, and each match gives back a match ID, which is the hash of the pattern name, plus the start and end token positions. "
         "Here is the SolarPower example from the notebook. Pattern one: a single token whose lowercase form is solarpower. Pattern two: two tokens, solar then power. Pattern three: solar, then any punctuation token, then power, which catches solar hyphen power. "
         "Because we use LOWER, capital Solar Power also matches. And remember, a single space is not a token, so solar power is just two tokens with nothing between them. "
         "All three patterns are added under one name, SolarPower, so the consultancy gets every spelling in one list."),

dict(title="Quantifiers and matchable attributes",
     table=[["OP", "Meaning"],
            ["!", "negate - the token must match 0 times"],
            ["?", "optional - match 0 or 1 time"],
            ["+", "match 1 or more times"],
            ["*", "match 0 or more times"]],
     colw=[1.5, 6],
     code=["# one pattern for solar power / solar-power / solar--power:",
           "[{'LOWER': 'solar'}, {'IS_PUNCT': True, 'OP': '*'}, {'LOWER': 'power'}]",
           "# attributes: ORTH, LOWER, LENGTH, IS_ALPHA, IS_DIGIT, IS_UPPER, IS_PUNCT,",
           "#   IS_STOP, LIKE_NUM, LIKE_URL, LIKE_EMAIL, POS, TAG, DEP, LEMMA, SHAPE, ENT_TYPE",
           "# wildcard: {} = any token  ->  [{'ORTH': '#'}, {}] finds hashtags"],
     box=("Lemma trap", ["The lemma of the ADJECTIVE 'powered' is still 'powered', not 'power' - so {'LEMMA': 'power'} misses 'solar-powered'. Explicit token patterns are often safer."]),
     say="The O P key adds quantifiers, just like in regex. Exclamation means negate: the token must match zero times. Question mark means optional, zero or one time. Plus means one or more. Star means zero or more. "
         "With star, one pattern can replace patterns two and three: solar, then zero or more punctuation tokens, then power. That catches solar power, solar hyphen power and even solar double hyphen power. "
         "You can match on many attributes: ORTH for exact text, LOWER, LENGTH, is alpha, is digit, is punct, is stop, like num, like url, like email, P O S, TAG, D E P, LEMMA, SHAPE, and ENT TYPE for the entity label. "
         "An empty dictionary is a wildcard meaning any token. So hash followed by an empty dictionary finds hashtags. "
         "Finally, a trap. You might think matching on the lemma power catches solar powered. But the lemma of the adjective powered is still powered, not power. So explicit token patterns are often safer."),

dict(title="PhraseMatcher: matching term lists",
     bullets=["Instead of token patterns, give a LIST OF PHRASES: 'voodoo economics', 'supply-side economics' ...",
              "Phrases are turned into Doc objects and matched against the text",
              "Much more efficient than the Matcher for LONG terminology lists",
              "To see context: take a wider slice around the match (doc[start-5:end+5]) or find the sentence that contains it"],
     table=[["Use Matcher when...", "Use PhraseMatcher when..."],
            ["you need token RULES: POS, lemma, shape, quantifiers", "you have a fixed LIST of terms"],
            ["e.g. 'solar' + optional punctuation + 'power'", "e.g. 800 energy-policy terms, all bank names, all drug names"]],
     colw=[5, 5],
     say="The second tool is the PhraseMatcher. Instead of writing token patterns, you simply give it a list of phrases, like voodoo economics and supply side economics from the notebook. The phrases are turned into Doc objects and matched against the text. "
         "For long terminology lists, it is much more efficient than the Matcher. "
         "To see the context of a match, take a wider slice of tokens around it, for example five tokens before and after, or find the sentence that contains the match. "
         "So when do you use which? Use the Matcher when you need token rules, like part of speech, lemma, shape or quantifiers. For example, solar, then optional punctuation, then power. "
         "Use the PhraseMatcher when you have a fixed list of terms, like eight hundred energy policy terms, all bank names, or all drug names in a hospital."),

dict(title="How to solve ANY POS / NER / matching scenario",
     bullets=["1. Entities: list EVERY one with its label; watch GPE vs LOC, NORP, ORDINAL vs CARDINAL, DATE vs TIME",
              "2. Explain multi-token entities ('$6 million' = 3 tokens)",
              "3. Missed entity? -> manual Span with a label, or PhraseMatcher for every occurrence",
              "4. POS: give coarse AND fine tag; explain ambiguity with context (read, wind, meeting)",
              "5. Matcher: one dict per token, LOWER / IS_PUNCT / OP; avoid the lemma trap",
              "6. Long term list -> PhraseMatcher; show context with a wider slice or the sentence",
              "7. displaCy: style='dep' for the tree, style='ent' for entities"],
     box=("Coming next", ["Lecture 5: Machine learning for text classification and the classification metrics."]),
     say="Here's the recipe for any question in this area. One, for entities, list every one with its label, and watch the tricky pairs: G P E versus L O C, N O R P for nationalities, ordinal versus cardinal, and date versus time. "
         "Two, explain multi token entities. Three, if the model misses an entity, fix it with a manual Span, or a PhraseMatcher for every occurrence. "
         "Four, for part of speech, give both the coarse and the fine tag, and explain ambiguity using context, like read, wind or meeting. "
         "Five, for the Matcher, write one dictionary per token using LOWER, is punct and O P, and avoid the lemma trap. Six, for long term lists use the PhraseMatcher, and show context with a wider slice or the sentence. "
         "And seven, displaCy style dep draws the tree, and style ent highlights entities. In the final lecture, we cover machine learning for text classification and the classification metrics."),
]
