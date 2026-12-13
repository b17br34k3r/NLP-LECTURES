TITLE = "Lecture 1 - Text Preprocessing: Cleaning, Normalization & Regex"
FILENAME = "Lecture 1 - Text Preprocessing.mp4"

SLIDES = [
dict(title="Lecture 1: Text Preprocessing",
     bullets=["What NLP is, and why raw text is hard for a computer",
              "The five-step preprocessing pipeline",
              "Cleaning and normalization of messy, real messages",
              "Regular expressions: reading and writing patterns",
              "Stop words: when removing them destroys meaning",
              "A full worked scenario, the way an exam will ask it"],
     box=("Goal of this lecture", ["After this video you should be able to take ANY messy message - WhatsApp, tweet, review - design a pipeline for it and defend every step."]),
     say="Welcome to lecture one of this N L P series. Today we cover text preprocessing, which is the foundation of everything else in the course. "
         "We will start with what natural language processing is and why raw text is so difficult for a computer. Then we will learn the five step preprocessing pipeline, "
         "how to clean and normalize messy real world messages, how to read and write regular expressions, and why removing stop words can sometimes destroy meaning. "
         "At the end, we will solve a complete scenario, step by step, exactly the way an exam question would ask it. By the end of this video, you should be able to take any messy message and design a pipeline for it, and defend every single choice."),

dict(title="What is NLP?",
     bullets=["Natural Language Processing teaches computers to work with human language: read it, split it, tag it, and make decisions from it",
              "A computer only sees a string of characters - meaning has to be built up step by step",
              "Real-world NLP you use every day:",
              "- Gmail moving a scam email to the Spam folder (spam vs ham)",
              "- Daraz or Amazon showing 'customers liked this product' (sentiment of reviews)",
              "- A bank finding trends in thousands of complaint forms",
              "- 'Hey Google, play this song' (understanding a command)"],
     say="So what is N L P? Natural language processing is the field that teaches computers to work with human language. That means reading text, splitting it into pieces, tagging those pieces, and finally making decisions from them. "
         "Here is the key idea. A computer does not see words or meaning. It only sees a long string of characters. Everything we call meaning has to be built up step by step. "
         "You use N L P every single day. When Gmail moves a scam email into your spam folder, that is text classification, spam versus ham, where ham simply means a legitimate message. "
         "When Daraz or Amazon summarizes what customers liked about a product, that is sentiment analysis of reviews. When a bank reads thousands of complaint forms to find common problems, that is trend analysis. "
         "And when you say, hey Google, play this song, the system must understand a command. All four of these are N L P use cases, and in your slides they appeared as a quick quiz. The answer is: all of them."),

dict(title="Why raw text is hard for a computer",
     table=[["Problem", "What it means", "Example"],
            ["Most words are rare", "Many words appear only once or twice (Zipf's law)", "'thrombocytopenia' in a medical report"],
            ["Different words, same meaning", "String matching treats them as unrelated", "big / large / huge; buy / purchase"],
            ["Same words, different order", "Order changes the meaning completely", "'The man bit the dog' vs 'The dog bit the man'"],
            ["Splitting is hard", "Even word boundaries are tricky", "Don't, Dr., 9:30,"]],
     colw=[2.2, 3.2, 3.4],
     say="Why is raw text hard? There are four big problems. First, most words are rare. In any big collection of text, a huge number of words appear only once or twice. This is called Zipf's law. A model learns almost nothing about a word it has seen only once, like thrombocytopenia in a medical report. "
         "Second, different words can mean the same thing. Big, large and huge are almost identical in meaning, but to a computer they are three completely unrelated strings. "
         "Third, the same words in a different order can mean something totally different. The man bit the dog, versus, the dog bit the man. Same words, opposite story. "
         "Fourth, even splitting text into words is hard. Look at don't, doctor with a dot, or nine thirty followed by a comma. Where exactly does a word begin and end? "
         "This is why we add linguistic knowledge, like tokens, parts of speech, lemmas and entities, instead of working with raw characters alone."),

dict(title="Preprocessing is like washing sabzi",
     table=[["In the kitchen", "In NLP"],
            ["Wash off the mud", "Remove URLs, HTML tags, junk"],
            ["Chop into pieces", "Tokenization"],
            ["Make pieces the same size", "Normalization (case, spelling)"],
            ["Peeling the potato too hard", "Losing meaning - e.g. deleting 'not'"]],
     box=("Remember", ["Clean the text, without throwing away anything important."]),
     say="Your slides use a lovely analogy. Preprocessing is like washing vegetables before cooking. Before ammi cooks, she washes off the mud, cuts the stems, and chops everything into pieces. "
         "In N L P, washing off the mud means removing URLs, HTML tags and other junk. Chopping into pieces is tokenization. Making pieces the same size is normalization, such as fixing upper and lower case or spelling variants. "
         "But here is the warning. If you peel the potato too hard, you throw half of it away. In text, over peeling means losing meaning. The classic example is deleting the word not. "
         "So the golden rule of preprocessing is: clean the text, without throwing away anything important. Keep this sentence in mind, because almost every exam scenario is testing whether you understand it."),

dict(title="Meet the patient: a real messy message",
     code=['"Sirrr kal ka QUIZ cancel hai??? check',
           ' https://uajk.edu.pk/notice #NLP @Ahmed  [crying emojis]"'],
     table=[["Messiness", "Where you see it"],
            ["Case differences", "QUIZ vs quiz"],
            ["Elongation", "Sirrr, ???"],
            ["Emojis (carry emotion)", "crying emojis"],
            ["URL (adds nothing to meaning)", "https://uajk.edu.pk/notice"],
            ["Hashtag & mention", "#NLP, @Ahmed"],
            ["Code-mixing", "English + Roman Urdu (kal ka ... hai)"]],
     colw=[3, 4],
     say="Let's meet our patient. This is a real style WhatsApp message from your slides. Sirrr, kal ka quiz cancel hai, question mark question mark question mark, check, then a university link, hashtag N L P, at Ahmed, and some crying emojis. "
         "How many kinds of messiness can you see? There are six. One, case differences: QUIZ is written in capitals, but quiz in small letters is the same word. "
         "Two, elongation: sir is written with three r's, and there are three question marks. Three, emojis. Be careful here, because emojis carry emotion. The crying face tells us the student is upset. "
         "Four, a URL, which adds almost nothing to the meaning of the sentence. Five, a hashtag and a mention, hashtag N L P and at Ahmed. And six, code mixing: English words mixed with Roman Urdu, like kal ka, and hai. "
         "In an exam, if you are asked to identify messiness, always quote the exact part of the message, just like this table does."),

dict(title="The five-step preprocessing pipeline",
     table=[["Step", "What it does", "Example"],
            ["1. Clean", "Strip URLs, HTML tags, @mentions", "https://... -> <URL>"],
            ["2. Normalize", "Fix case, elongation, spelling variants", "Sirrr -> sir, QUIZ -> quiz"],
            ["3. Tokenize", "Split into sentences and words", "Don't -> Do | n't"],
            ["4. Stop words", "OPTIONALLY drop very common words", "the, is, a, ka, ki"],
            ["5. Stem / lemma", "Reduce words to a base form", "studies -> study"]],
     colw=[2, 4, 3.4],
     box=("Key idea", ["Every step is optional, and the ORDER matters. You choose the steps that suit your problem."]),
     say="Here is the standard five step pipeline. Step one, clean: strip out URLs, HTML tags and mentions. Step two, normalize: fix the case, fix elongation, and unify spelling variants. "
         "Step three, tokenize: split the text into sentences and then into words. Step four, stop words: optionally drop very common words. And step five, stem or lemmatize: reduce each word to a base form. "
         "Now the most important point on this slide. Every step is optional, and the order matters. You do not blindly apply all five. You choose steps based on your problem. "
         "For example, a sentiment model must keep the word not, so you would be very careful with step four. A search engine does not care about readability, so it can stem aggressively in step five. "
         "When an exam asks you to design a pipeline, always say why each step is there, and why it sits in that position."),

dict(title="Step 1 & 2: Cleaning and normalization",
     table=[["Technique", "What to do", "Watch out for"],
            ["Remove noise", "Delete URLs, HTML, @mentions - or replace with <URL>, <USER>", "Placeholders keep the info 'a link was here'"],
            ["Lowercase", "QUIZ = quiz = Quiz", "'US' (country) and 'us' (pronoun) become the same"],
            ["Fix elongation", "Sirrrr -> sir,  ????? -> ?", "Elongation can show emotion ('soooo good')"],
            ["Spelling variants", "acha / achha / achaa -> one form", "Needs a lookup list built for YOUR data"]],
     colw=[2, 3.8, 3.6],
     say="Let's go deeper into cleaning and normalization. Removing noise means deleting URLs, HTML tags and mentions. But a smarter choice is to replace them with placeholders, like angle bracket URL, or angle bracket USER. "
         "Why? Because the placeholder keeps the information that a link was here, without keeping the useless details of the link. For spam detection, the fact that a message contains a link can be a very strong signal. "
         "Lowercasing makes QUIZ, quiz and Quiz the same word, which shrinks the vocabulary. But watch out: U S in capitals is a country, and us in lowercase is a pronoun. After lowercasing, they become identical. "
         "Fixing elongation turns sirrrr into sir and five question marks into one. And spelling variants are very common in Roman Urdu. Acha, achha and achaa should all become one form. There is no rule for this. You need a lookup list built for your own data."),

dict(title="Regular expressions: the pocket guide",
     table=[["Pattern", "Meaning", "Matches in 'Room 12, call 0345-1234567'"],
            ["\\d", "any single digit", "1, 2, 0, 3 ..."],
            ["\\d+", "one or more digits", "12, 0345, 1234567"],
            ["\\w+", "a word (letters, digits, _)", "Room, 12, call ..."],
            ["\\s", "a whitespace character", "the spaces"],
            ["[A-Z]", "one capital letter", "R"],
            ["^Room", "'Room' at the START of the text", "Room"],
            ["\\d{4}-\\d{7}", "exactly 4 digits, a dash, 7 digits", "0345-1234567"],
            ["?", "the item before it is OPTIONAL", "https? matches http and https"]],
     colw=[2, 3.6, 3.8],
     say="Regular expressions, or regex, are patterns that describe text. Regex does the dirty work of cleaning. Let's read this pocket guide using the example, Room 12, call 0345 dash 1234567. "
         "Backslash d means any single digit. Backslash d plus means one or more digits, so it matches 12, 0345 and 1234567 as whole numbers. The plus always means one or more of the thing before it. "
         "Backslash w plus means a word made of letters, digits or underscore. Backslash s is a whitespace character, like a space. Square brackets A to Z matches one capital letter, here the R of Room. "
         "The caret symbol means at the start of the text, so caret Room only matches if Room is the very first word. Curly braces give an exact count, so backslash d, curly 4, dash, backslash d, curly 7 means exactly four digits, a dash and seven digits: a phone number. "
         "And the question mark makes the item before it optional. So h t t p s question mark matches both http and https."),

dict(title="The three cleaning patterns you must know",
     table=[["Pattern", "Read it as", "Finds"],
            ["https?://\\S+", "'http' + optional 's' + '://' + any NON-space characters", "a URL"],
            ["@\\w+", "'@' followed by word characters", "a mention like @Ahmed"],
            ["(.)\\1{2,}", "any character, then the SAME character repeated 2+ more times (3+ in total)", "elongation: sirrr, ???, !!!!"]],
     colw=[2.2, 5, 2.4],
     code=['re.sub(r"https?://\\S+", " <URL> ", msg)',
           're.sub(r"@\\w+", " <USER> ", msg)',
           're.sub(r"(.)\\1{2,}", r"\\1", msg)      # sirrr -> sir',
           '# result: "sir kal ka quiz cancel hai? check <url> <user>"'],
     say="These are the three cleaning patterns from your slides, and you must be able to explain every part. "
         "First, the URL pattern: h t t p s question mark, colon slash slash, backslash capital S plus. Read it as: the letters http, an optional s, then colon slash slash, then one or more non space characters. Capital S means anything that is not whitespace, so the match continues until the URL ends at a space. "
         "Second, the mention pattern: the at sign, followed by backslash w plus, one or more word characters. That catches at Ahmed. "
         "Third, the elongation pattern. Round brackets around a dot capture any single character. Backslash 1 means the same character again, and curly 2 comma means two or more more times. So in total, a character repeated three or more times. "
         "We replace it with backslash 1, which is just one copy of that character. So s i r r r becomes sir. Notice the result at the bottom: sir kal ka quiz cancel hai, check, U R L, user."),

dict(title="Writing your own regex: Pakistani mobile numbers",
     bullets=["Task: match 0345-1234567 AND 03451234567",
              "Start with the fixed part: 03",
              "Then two more digits for the network code: \\d{2}",
              "The dash is optional: -?",
              "Then exactly seven digits: \\d{7}"],
     code=["03\\d{2}-?\\d{7}",
           "test on: 'call 0312-9876543 or 03001234567'  -> both match"],
     box=("Exam tip", ["Always test a regex on real examples. A pattern that 'looks right' is wrong surprisingly often.",
                       "Order matters: in the slide code, lowercasing came LAST, so <URL> became <url>."]),
     say="Now let's write our own regex, like the pair task in your slides. The task is to match Pakistani mobile numbers written both as 0345 dash 1234567 and as 03451234567 with no dash. "
         "Think in pieces. Every number starts with zero three, so we write that literally. Then come two more digits for the network, like 45 or 12, so backslash d, curly 2. "
         "Then the dash, which might or might not be there. Which symbol means optional? The question mark. So dash question mark. Finally, exactly seven digits: backslash d, curly 7. "
         "Put it together: zero three, backslash d curly 2, dash question mark, backslash d curly 7. Test it on, call 0312 dash 9876543 or 03001234567, and both match. "
         "Two exam tips. Always test a regex on real examples, because a pattern that looks right is wrong surprisingly often. And remember order matters. In the slide code, lowercasing was done last, so the placeholder U R L in capitals became url in small letters. In that case it was fine, but you should notice it and mention it."),

dict(title="Step 4: Stop words - helpful or harmful?",
     table=[["What they are", "Why remove them", "The danger"],
            ["Very common words: the, is, a, of ... and Urdu hai, ka, ki, ke", "Smaller vocabulary, faster models, focus on content words",
             "'not', 'no', 'nahi' are often ON the list. 'not good' -> 'good'. The meaning FLIPS!"]],
     colw=[3, 3, 3.4],
     bullets=["spaCy has a built-in list of about 326 English stop words",
              "You can ADD a word (e.g. 'btw') or REMOVE one (e.g. 'not', 'nahi') - add in lowercase"],
     box=("Rule", ["Always LOOK at the stop-word list before using it, and EDIT it for your task."]),
     say="Step four is stop words. Stop words are very common words that carry little content by themselves, like the, is, a, of, and in Urdu, hai, ka, ki, ke. "
         "Why remove them? They make the vocabulary smaller, models faster, and they help the model focus on content words like quiz, cancel and late. "
         "But here is the danger, and examiners love it. Negation words like not, no and nahi are often on the stop word list. If you remove them, not good becomes good. The meaning completely flips. "
         "Imagine a restaurant review system: the food was not good, becomes, food good. Your sentiment model now thinks a complaint is praise. "
         "spaCy has a built in list of roughly three hundred and twenty six English stop words. You can add words like b t w, or remove words like not. Always add them in lowercase. "
         "The rule: always look at the stop word list before you use it, and edit it for your task."),

dict(title="Class vote: which step destroys meaning most?",
     code=['Review: "Not bad at all [laughing emoji] but delivery was SO late"'],
     table=[["Option", "Effect on sentiment"],
            ["A. Lowercasing", "SO -> so: loses a little emphasis. Minor."],
            ["B. Removing stop words", "Deletes 'not' (and 'at', 'all', 'but') -> 'bad ... delivery late'. Positive part becomes NEGATIVE. Worst!"],
            ["C. Removing emojis", "Loses the laughing emotion - also harmful"],
            ["D. Stemming", "delivery -> deliveri: ugly but meaning kept"]],
     colw=[2.4, 7],
     box=("Answer", ["B - removing stop words does the most damage because it deletes the negation 'not'. Emoji removal (C) also loses emotion."]),
     say="Here is the class vote from your slides. The review says: not bad at all, with a laughing emoji, but delivery was so late. Which step hurts the sentiment the most? "
         "Option A, lowercasing. Capital SO becomes small so. We lose a little emphasis, but the meaning stays. Minor damage. "
         "Option B, removing stop words. This deletes not, and also at, all and but. The first half, not bad at all, which is actually positive, becomes just, bad. So the model sees bad, delivery, late, which is fully negative. This is the worst. "
         "Option C, removing emojis. The laughing face shows the person is relaxed and joking, so we also lose emotion. That is harmful too, and worth mentioning. "
         "Option D, stemming. Delivery becomes d e l i v e r i. It looks ugly, but the meaning is kept. "
         "So the answer is B. Removing stop words does the most damage, because it deletes the negation."),

dict(title="Measuring vocabulary shrink",
     bullets=["Take ~20 real (anonymised) messages",
              "Count UNIQUE tokens at each stage: raw -> lowercased -> stop words removed -> stemmed",
              "Predict first: which step shrinks the vocabulary most?",
              "Then pick 3 messages and CHECK: did the meaning survive?"],
     code=["toks = [t for m in msgs for t in nltk.word_tokenize(m)]",
           'print("raw:", len(set(toks)))',
           "low  = [t.lower() for t in toks];        print(len(set(low)))",
           "stem = [ps.stem(t) for t in low];         print(len(set(stem)))"],
     box=("Why this matters", ["A smaller vocabulary is only good if the meaning survives. You measure BOTH: the size and the meaning."]),
     say="How do we prove that preprocessing helps? We measure vocabulary shrink. Take around twenty real messages, with names removed. Count the number of unique tokens at each stage: the raw text, after lowercasing, after removing stop words, and after stemming. "
         "The code uses a Python set, because a set keeps only unique items, so the length of the set is the vocabulary size. "
         "Every step makes the vocabulary smaller. But a smaller vocabulary is only good if the meaning survives. So the second half of the experiment is just as important: pick three messages and read them after each step. Did the meaning survive? "
         "In an exam, if asked how you would evaluate your pipeline, give both parts: count unique tokens at each stage, and manually check meaning on a few examples."),

dict(title="Worked scenario: a university helpdesk chatbot",
     code=['M1: "Sirrr kal ka QUIZ cancel hai??? check https://uajk.edu.pk/notice @Ahmed"',
           'M2: "Portal nahi chal raha. NOT working since morning"',
           'M3: "acha ok, call me on 0345-1234567 plz"'],
     bullets=["Task: design a pipeline for a SENTIMENT model + FAQ search. Justify each step."],
     table=[["Step", "Decision for this bot", "Why"],
            ["1. Clean", "URL -> <URL>, @Ahmed -> <USER>, phone -> <PHONE>", "Keep the fact, drop useless details and privacy data"],
            ["2. Normalize", "lowercase; sirrr -> sir; ??? -> ?; acha/achha -> acha", "One form per word -> smaller vocabulary"],
            ["3. Tokenize", "real tokenizer, not split()", "separates punctuation and contractions"],
            ["4. Stop words", "remove, BUT keep not / no / nahi; keep emojis", "negation and emojis carry sentiment"],
            ["5. Stem/lemma", "lemmatize (or skip) for Roman Urdu", "stemmers don't understand Roman Urdu"]],
     colw=[1.8, 4.2, 3.6],
     say="Let's solve a full scenario, exam style. A university helpdesk chatbot reads WhatsApp messages and sends them to a sentiment model and a FAQ search system. Design a pipeline and justify it. "
         "Step one, clean. Replace the URL with a URL placeholder, the mention with a USER placeholder, and the phone number with a PHONE placeholder. Why placeholders? We keep the fact that a link or number was there, but drop the useless details, and we also protect the student's privacy. "
         "Step two, normalize. Lowercase, turn sirrr into sir, three question marks into one, and map acha and achha to one form using a lookup list. Important: do the lowercasing after you have identified things like URLs, and remember your placeholders will become lowercase too. "
         "Step three, tokenize with a real tokenizer, not split, so punctuation and contractions are separated. "
         "Step four, stop words. Yes, remove common words, but edit the list so that not, no and nahi survive. In message two, portal nahi chal raha, removing nahi would make it, portal chal raha, the portal is working. That is the opposite meaning! Also keep the emojis, because they carry emotion. "
         "Step five. Stemmers like Porter only understand English, and neither stemming nor lemmatization understands Roman Urdu, so either lemmatize English words only, or skip this step. That is a complete, justified answer."),

dict(title="How to solve ANY preprocessing scenario",
     bullets=["1. Identify the messiness - quote the exact text (case, elongation, URL, mention, emoji, code-mixing, numbers)",
              "2. Identify the TASK - sentiment? search? spam? This decides which steps are safe",
              "3. Walk the 5 steps in order; for each one say WHAT it does to THIS text and WHY",
              "4. Write regex for anything pattern-like, and explain each symbol",
              "5. Point out the dangers: negation, emojis, 'US' vs 'us', placeholder case, Roman Urdu",
              "6. Say how you'd evaluate: vocabulary shrink + check meaning on examples"],
     box=("Coming next", ["Lecture 2: Tokenization and sentence segmentation in depth - and why split() is not a tokenizer."]),
     say="Let's finish with a recipe that solves any preprocessing scenario. First, identify the messiness, and quote the exact text: case, elongation, URLs, mentions, emojis, code mixing, numbers. "
         "Second, identify the task. Is it sentiment, search or spam detection? The task decides which steps are safe. For sentiment, negation and emojis are precious. For search, you can be more aggressive. "
         "Third, walk through the five steps in order. For each step, say what it does to this specific text, and why. "
         "Fourth, write a regex for anything pattern like, such as URLs, mentions or phone numbers, and explain each symbol. "
         "Fifth, point out the dangers: negation, emojis, the U S versus us problem, the placeholder becoming lowercase, and Roman Urdu. "
         "And sixth, say how you would evaluate: measure vocabulary shrink and check the meaning on real examples. "
         "In the next lecture, we go deep into tokenization and sentence segmentation, and you will see exactly why split is not a tokenizer. See you there."),
]
