TITLE = "Lecture 2 - spaCy vs NLTK, Tokenization & Sentence Segmentation"
FILENAME = "Lecture 2 - Tokenization and Sentence Segmentation.mp4"

SLIDES = [
dict(title="Lecture 2: Tokenization & Sentence Segmentation",
     bullets=["spaCy vs NLTK: which library, and when",
              "spaCy's processing pipeline and the Doc object",
              "Why split() is NOT a tokenizer",
              "spaCy's tokenizer rules: prefix, suffix, infix, exception",
              "Tracing \"We're moving to L.A.!\" step by step",
              "Sentence segmentation: why a full stop is a hint, not a rule"],
     say="Welcome to lecture two. Today we look at the tools, spaCy and N L T K, and then two of the most important first steps in any N L P system: tokenization, which splits text into words, and sentence segmentation, which splits text into sentences. "
         "We will see why Python's split function is not a real tokenizer, learn spaCy's four tokenization rules, prefix, suffix, infix and exception, trace a complete example step by step, and finally understand why sentence splitting is harder than it looks."),

dict(title="spaCy vs NLTK",
     table=[["", "spaCy", "NLTK (Natural Language Toolkit)"],
            ["Released", "2015 (newer)", "2001 (much older)"],
            ["Algorithms", "Usually ONE method per task - the most efficient one. You can't choose.", "MANY methods per task - you can choose, but less efficient"],
            ["Speed", "Much faster for common tasks", "Slower"],
            ["Gaps / strengths", "No ready-made sentiment model. NO stemmer (lemmatization only)", "Has sentiment tools and stemmers (Porter, Snowball)"]],
     colw=[2, 4, 4],
     box=("In this course", ["We mainly use spaCy (state of the art, efficient) and switch to NLTK when it is easier - e.g. stemming and sentiment analysis."]),
     say="Let's compare the two libraries. spaCy is an open source N L P library released in 2015. It is designed to handle N L P tasks with the most efficient implementation of common algorithms. "
         "For most tasks, spaCy has only one method, the most efficient one currently available. That makes it fast, but you cannot choose an alternative algorithm. "
         "N L T K, the natural language toolkit, was released in 2001, so it is much older. It offers many methods for each task, so you can choose, but its implementations are less efficient and slower. "
         "spaCy has some gaps. It has no pre built model for sentiment analysis, and it has no stemmer at all, it only does lemmatization. N L T K has sentiment tools and the Porter and Snowball stemmers. "
         "So in this course, we use spaCy as the main tool, and switch to N L T K when it is easier. A real world analogy: spaCy is like a fast automatic car with one gearbox, N L T K is like a workshop full of tools. Use the right one for the job."),

dict(title="spaCy's processing pipeline",
     code=["nlp = spacy.load('en_core_web_sm')     # the language model",
           "doc = nlp(\"Tesla is buying a U.K. startup for $6 million\")"],
     table=[["Component", "What it adds"],
            ["Tokenizer", "Splits text into tokens (ALWAYS first)"],
            ["Tagger", "Part-of-speech tags"],
            ["Parser", "Dependency labels, sentence boundaries, noun chunks"],
            ["NER", "Named entities (people, places, money ...)"],
            ["Lemmatizer", "Base forms (lemmas)"]],
     colw=[2.5, 7],
     box=("Key objects", ["nlp = the loaded model   |   Doc = processed text with all annotations   |   Token = one piece   |   Span = a slice of a Doc   |   Vocab = shared store of words (as hash numbers)"]),
     say="When you pass text to spaCy's n l p object, which is the loaded language model, the text goes through a processing pipeline. "
         "The tokenizer always runs first and splits the text into tokens. Then the tagger adds part of speech tags. The parser adds dependency labels, sentence boundaries and noun chunks. The named entity recognizer finds people, places, money and so on. And the lemmatizer adds base forms. "
         "The result is a Doc object, which holds the processed text, a sequence of tokens with all their annotations, while still keeping the original text. "
         "A Token is one piece of text. A Span is a slice of a Doc, from a start token up to, but not including, an end token. And the Vocab is a shared store of all words, where text values are stored as hash numbers to save memory and speed things up. "
         "Components can be disabled, added or reordered, which becomes important when we customise sentence splitting later in this lecture."),

dict(title="What is tokenization?",
     bullets=["Breaking the original text into component pieces called TOKENS (words, punctuation, numbers, symbols)",
              "Tokens are pieces of the ORIGINAL text - no stems, no lemmas, nothing about places or money yet",
              "Tokens are the building blocks of a Doc: all meaning is derived from tokens and their relationships",
              "A Doc has a fixed number of tokens - you can read them by index or slice, but cannot reassign them",
              "A tokenizer is a set of careful rules, not magic"],
     box=("Real-world example", ["Google Search must tokenize 'Don't miss Pakistan's match at 9:30!' before it can match 'Pakistan' to news pages. If 'Pakistan's' stayed one token, it would never match 'Pakistan'."]),
     say="Tokenization is the process of breaking the original text into component pieces, called tokens. Tokens can be words, punctuation marks, numbers or symbols. "
         "Notice that tokens are pieces of the original text. At this stage there is no conversion to stems or lemmas, and nothing about organizations, places or money. That comes later in the pipeline. "
         "Tokens are the basic building blocks of a Doc. Everything that helps us understand meaning is derived from tokens and their relationships to one another. "
         "A Doc has a fixed number of tokens. You can read a token by its index or take a slice, but you cannot reassign a token. "
         "Here is a real world example. Google Search receives, don't miss Pakistan's match at nine thirty. If Pakistan apostrophe s stays as one token, it will never match pages about Pakistan. A tokenizer splits it into Pakistan and apostrophe s, so the match works."),

dict(title="Why split() is NOT a tokenizer",
     code=['Input:  "Don\'t text me at 9:30, I\'m in Dr. Khan\'s class."',
           "split(): Don't | text | me | at | 9:30, | I'm | in | Dr. | Khan's | class.",
           "spaCy:   Do | n't | text | me | at | 9:30 | , | I | 'm | in | Dr. | Khan | 's | class | ."],
     table=[["Problem with split()", "Consequence for the model"],
            ["Punctuation glued to words: '9:30,'  'class.'", "'class.' and 'class' become TWO different vocabulary entries"],
            ["Contractions not separated: Don't, I'm", "the negation n't is hidden inside one token"],
            ["Possessives not separated: Khan's", "'Khan' is never matched as a name"],
            ["No knowledge of abbreviations", "a naive rule would wrongly split 'Dr.' or end a sentence there"]],
     colw=[4, 5],
     say="Now the famous example from your slides. Input: don't text me at nine thirty, I'm in doctor Khan's class. "
         "If we use split, we just cut on spaces. We get don't as one piece, nine thirty with a comma glued on, I'm, doctor with a dot, Khan's, and class with a full stop glued on. "
         "A real tokenizer like spaCy gives: do, n apostrophe t, text, me, at, nine thirty, comma, I, apostrophe m, in, doctor with its dot, Khan, apostrophe s, class, and the full stop. "
         "Why does this matter? Because with split, class with a dot and class without a dot become two different vocabulary entries, so the model thinks they are different words. "
         "The negation n apostrophe t is hidden inside don't, so a sentiment model can't see it. Khan is never matched as a name because it is stuck to apostrophe s. "
         "But notice the tokenizer is also smart. It knows that doctor with a dot is an abbreviation, so it keeps the dot attached. As your slides say, a tokenizer is a set of careful rules, not magic."),

dict(title="spaCy's four tokenizer rules",
     table=[["Rule", "Meaning", "Examples"],
            ["Prefix", "Character(s) at the BEGINNING", "$  (  \"  ¿     e.g. '$' in $6"],
            ["Suffix", "Character(s) at the END", "km  )  ,  .  !  \"     e.g. 'km' in 5km"],
            ["Infix", "Character(s) IN BETWEEN", "-  --  /  ...     e.g. '-' in snail-mail"],
            ["Exception", "Special-case rule: split a string into several tokens, OR stop a token being split by punctuation rules", "let's -> let | 's ;  U.S. and St. stay whole"]],
     colw=[1.6, 4.4, 3.6],
     bullets=["Process: first split on whitespace, then check each piece from both ends for prefixes and suffixes, and inside for infixes; exceptions are checked along the way"],
     say="spaCy's tokenizer first splits the text on whitespace. Then it looks at each piece from both ends, checking for special characters, using four types of rule. "
         "A prefix is a character or characters at the beginning, like the dollar sign, an opening bracket, or an opening quote. In dollar six, the dollar sign is a prefix and becomes its own token. "
         "A suffix is at the end, like k m, a closing bracket, a comma, a full stop, an exclamation mark or a closing quote. In five k m, the k m is a suffix, giving five and k m. "
         "An infix is in between, like a hyphen, double hyphen, slash or ellipsis. "
         "An exception is a special case rule. It can split one string into several tokens, like let's into let and apostrophe s. Or it can stop a token from being split, like U dot S dot or S t dot for street, which stay whole even though they contain dots. "
         "In the exam, explaining these four with one example each is a very common question. Learn this table."),

dict(title="Trace: \"We're moving to L.A.!\"",
     table=[["Step", "Result"],
            ["Original text", "\"We're moving to L.A.!\""],
            ["Split on whitespace", "\"We're  |  moving  |  to  |  L.A.!\""],
            ["Prefix removed", "\"  |  We're  |  moving  |  to  |  L.A.!\""],
            ["Exception applied", "\"  |  We  |  're  |  moving  |  to  |  L.A.!\""],
            ["Suffixes removed", "\"  |  We  |  're  |  moving  |  to  |  L.A.  |  !  |  \""],
            ["Exception: L.A. kept whole", "Done: \" We 're moving to L.A. ! \"  (8 tokens)"]],
     colw=[3, 6.4],
     say="Let's trace the example from your slides: quote, we're moving to L A, exclamation, close quote. "
         "Step one, split on whitespace. We get four pieces: quote we're, moving, to, and L A exclamation quote. "
         "Step two, check the start of the first piece. The opening quote is a prefix, so it is split off. "
         "Step three, we're matches an exception rule, so it is split into we and apostrophe r e. "
         "Step four, look at the end of the last piece. The closing quote is a suffix, split it off. The exclamation mark is also a suffix, split it off. "
         "Now we are left with L dot A dot. The final dot looks like a suffix, but L dot A dot is in the exception list, so it is kept whole. "
         "The final tokens are: quote, we, apostrophe r e, moving, to, L A, exclamation mark, quote. Eight tokens. In the exam, show every step like this table."),

dict(title="What spaCy keeps together - and what it splits",
     table=[["Text", "Tokens", "Why"],
            ["$3.50", "$  |  3.50", "$ is a prefix; the dot is part of a number"],
            ["5km", "5  |  km", "units are a suffix"],
            ["info@news.pk / www.uajk.edu.pk", "kept as ONE token", "punctuation inside an email / website stays"],
            ["isn't", "is  |  n't", "root verb + negation"],
            ["snail-mail", "snail  |  -  |  mail", "hyphen is an infix"],
            ["U.S.,  St.,  Dr.", "kept whole", "known abbreviations (exceptions)"],
            ["two spaces '  '", "one SPACE token", "only runs of 2+ spaces become tokens"]],
     colw=[3, 3, 4],
     say="Here is a summary of what spaCy keeps together and what it splits. Dollar three fifty becomes dollar and three point five zero. The dollar is a prefix, but the dot inside the number stays, because it is part of the number. "
         "Five k m becomes five and k m. Units are separated. An email address like info at news dot p k, or a website, is kept as one token, because punctuation inside an email or URL is part of it. "
         "Isn't becomes is and n apostrophe t, the root verb and the negation. Snail hyphen mail is split at the hyphen, which is an infix. Known abbreviations like U S, S t and doctor are kept whole. "
         "And one more detail: a single space is not a token, but a run of two or more spaces does become a token. "
         "I checked these with spaCy itself. For example, the trip costs dollar three fifty per five k m, gives dollar, three fifty, per, five, k m."),

dict(title="Sentence segmentation: harder than it looks",
     bullets=["'Dr. Khan arrived.' - one sentence or two?",
              "Decimals: 'My GPA is 3.5 this semester.'",
              "Abbreviations: e.g., etc., U.S., B.Sc.",
              "Urdu ends sentences with its own mark (the khatma ۔), not a full stop",
              "WhatsApp: often no punctuation at all, just new lines"],
     box=("Remember", ["A full stop is a HINT, not a RULE. Sentence tokenizers learn or encode the exceptions.",
                       "Real world: a news summarizer that splits 'Dr. Khan arrived.' into 'Dr.' + 'Khan arrived.' produces a broken summary."]),
     say="Sentence segmentation, or sentence splitting, divides a text into sentences. You might think, just split on full stops. But that fails in many places. "
         "Doctor Khan arrived. Is that one sentence or two? The dot after doctor is not the end of a sentence. "
         "Decimals: my G P A is three point five this semester. The dot in three point five is not a sentence end. "
         "Abbreviations like e g, etc, U S and B S c all contain dots. "
         "Urdu ends its sentences with its own mark, called the khatma, not with an English full stop. And WhatsApp messages often have no punctuation at all, just new lines. "
         "So remember this sentence from your slides: a full stop is a hint, not a rule. Sentence tokenizers learn or encode the exceptions. "
         "A real world example: a news summarizer that splits doctor Khan arrived into two sentences produces a broken summary, with a sentence that is just the word doctor."),

dict(title="Sentence segmentation in spaCy",
     bullets=["Some tokens are marked as sentence STARTS; sentences come from Doc.sents",
              "Doc.sents is a GENERATOR: sentences are made only when asked - you can't directly ask for 'sentence 2'. Convert to a list first: list(doc.sents)[1]",
              "Each sentence is a Span - just a start and end pointer into the original Doc",
              "Default splitter uses the dependency parse + end-of-sentence punctuation",
              "Custom rule (e.g. new sentence after ';') must be added BEFORE the parser",
              "spaCy refuses to change sentence starts AFTER parsing - to avoid inconsistent data",
              "You can replace the rules entirely - e.g. split ONLY on line breaks (a file of tweets)"],
     say="How does spaCy handle sentences? Some tokens are marked as the start of a sentence, and you get the sentences through doc dot sents. "
         "Doc dot sents is a generator. That means the sentences are not built until you ask for them. So you cannot directly ask for sentence number two. You first convert it into a list, and then take index one. "
         "Each sentence is a Span, which is just a start pointer and an end pointer into the original Doc. No text is copied. "
         "By default, spaCy decides sentence boundaries using the dependency parse together with end of sentence punctuation. "
         "If you want a custom rule, for example, start a new sentence after every semicolon, you must add your component before the parser in the pipeline. "
         "Why? Because spaCy refuses to change sentence starts after the parse is done, to avoid inconsistent data. The parser's results depend on the sentence boundaries. "
         "And you can replace the rules entirely. For example, for a file where every line is one tweet, you can split only on line breaks."),

dict(title="Worked scenario: a news summarizer",
     code=['"Dr. Khan\'s team (U.S.) said: \"We\'re moving to L.A.!\" The fee is $3.50; my GPA is 3.5.',
           ' Contact info@news.pk"'],
     table=[["Question", "Model answer"],
            ["Where does 'split on full stop' fail?", "after Dr. ; inside U.S. ; inside L.A. ; inside $3.50 ; inside 3.5 ; inside news.pk"],
            ["How does spaCy tokenize $3.50 / info@news.pk?", "$ | 3.50 (prefix, number dot kept); info@news.pk stays one token"],
            ["Want a new sentence after ';'?", "custom component that sets sentence starts, placed BEFORE the parser"],
            ["Tweet file, one tweet per line?", "replace the rules: split ONLY on line breaks"],
            ["Get the 2nd sentence?", "list(doc.sents)[1] - because doc.sents is a generator"]],
     colw=[3.6, 6],
     say="Let's solve a scenario. A start up builds a news summarizer and tests this paragraph: doctor Khan's team, U S in brackets, said, we're moving to L A. The fee is three dollars fifty, semicolon, my G P A is three point five. Contact info at news dot p k. "
         "Question one: where does split on full stop fail? After doctor, inside U S, inside L A, inside three fifty, inside three point five, and inside news dot p k. Six wrong splits. "
         "Question two: how does spaCy tokenize the money and email? Dollar is a prefix, three fifty stays together because the dot is part of a number. The email stays one token. "
         "Question three: the team wants a new sentence after each semicolon. Write a custom component that marks the token after a semicolon as a sentence start, and place it before the parser, because spaCy won't change sentence starts after parsing. "
         "Question four: for a file of tweets, one per line, replace the sentence rules entirely and split only on line breaks. "
         "Question five: to get the second sentence, convert the generator to a list and take index one."),

dict(title="How to solve ANY tokenization / segmentation scenario",
     bullets=["1. Show the split() output AND the real tokenizer output side by side",
              "2. Name the problems: glued punctuation, contractions, possessives, abbreviations",
              "3. For tricky strings, name the RULE: prefix, suffix, infix or exception",
              "4. For a trace, show every step: whitespace -> prefix -> exception -> suffix -> done",
              "5. For sentences, list every misleading dot: abbreviations, decimals, emails, URLs",
              "6. Custom rules go BEFORE the parser; doc.sents is a generator; sentences are Spans"],
     box=("Coming next", ["Lecture 3: Stemming (Porter & Snowball), lemmatization and stop words in depth."]),
     say="Here is the recipe for any tokenization or sentence scenario. One, show the split output and the real tokenizer output side by side. Two, name the problems: glued punctuation, contractions, possessives and abbreviations. "
         "Three, for every tricky string, name the rule that handles it: prefix, suffix, infix or exception. Four, if asked to trace, show every step in order: whitespace split, prefix, exception, suffix, done. "
         "Five, for sentences, list every misleading dot, like abbreviations, decimals, emails and URLs. And six, remember the three spaCy facts: custom sentence rules go before the parser, doc dot sents is a generator, and each sentence is a Span. "
         "In the next lecture we cover stemming with Porter and Snowball, lemmatization, and stop words in full detail. See you there."),
]
