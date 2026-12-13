SAY = [
# 1
"नमस्ते दोस्तों, NLP की इस video series के lecture one में आपका स्वागत है। आज का topic है text preprocessing, और यही पूरे course की foundation है। "
"पहले हम देखेंगे कि NLP क्या है और raw text computer के लिए इतना मुश्किल क्यों होता है। फिर हम five step preprocessing pipeline सीखेंगे, messy real world messages को clean और normalize करना सीखेंगे, regular expressions पढ़ना और लिखना सीखेंगे, "
"और समझेंगे कि stop words हटाने से कभी कभी meaning ही क्यों बदल जाता है। Lecture के end में हम एक पूरा scenario step by step solve करेंगे, बिल्कुल वैसे जैसे exam में पूछा जाता है। "
"इस video के बाद आप कोई भी messy message लेकर उसके लिए pipeline design कर पाएँगे, और हर step को justify भी कर पाएँगे।",
# 2
"तो NLP क्या है? Natural Language Processing वो field है जो computer को human language के साथ काम करना सिखाती है। यानी text को पढ़ना, उसे pieces में तोड़ना, उन pieces को tag करना, और फिर उनसे decision लेना। "
"सबसे important बात ये है कि computer को words या meaning दिखाई नहीं देते। उसे सिर्फ characters की एक लंबी string दिखती है। Meaning को हमें step by step build करना पड़ता है। "
"आप रोज़ NLP use करते हैं। जब Gmail किसी scam email को spam folder में डालता है, वो text classification है, spam versus ham, और ham का मतलब है legitimate message। "
"जब Daraz या Amazon बताता है कि customers को product के बारे में क्या पसंद आया, वो reviews का sentiment analysis है। जब कोई bank हज़ारों complaint forms पढ़कर common problems ढूँढता है, वो trend analysis है। "
"और जब आप बोलते हैं, hey Google, play this song, तो system को command समझनी पड़ती है। Slides के quiz में यही पूछा गया था, और answer है: ये चारों NLP के use cases हैं।",
# 3
"Raw text मुश्किल क्यों है? इसकी चार बड़ी problems हैं। पहली, ज़्यादातर words rare होते हैं। किसी भी बड़े text collection में बहुत सारे words सिर्फ एक या दो बार आते हैं, इसे Zipf's law कहते हैं। जो word model ने सिर्फ एक बार देखा, जैसे medical report में thrombocytopenia, उसके बारे में model लगभग कुछ नहीं सीख पाता। "
"दूसरी, अलग अलग words का meaning same हो सकता है। Big, large और huge का मतलब लगभग एक ही है, लेकिन computer के लिए ये तीन बिल्कुल अलग strings हैं। "
"तीसरी, same words अगर अलग order में हों तो meaning पूरी तरह बदल जाता है। The man bit the dog, और the dog bit the man। Words same हैं, कहानी उल्टी है। "
"चौथी, text को words में तोड़ना भी आसान नहीं है। Don't, doctor के बाद dot, या nine thirty के बाद comma को देखिए। Word कहाँ शुरू होता है और कहाँ खत्म? "
"इसीलिए हम raw characters के बजाय linguistic knowledge add करते हैं, जैसे tokens, parts of speech, lemmas और entities।",
# 4
"आपकी slides में एक बहुत प्यारी analogy है। Preprocessing सब्ज़ी धोने जैसा है। अम्मी cooking से पहले मिट्टी धोती हैं, डंठल काटती हैं, और सब कुछ छोटे pieces में काटती हैं। "
"NLP में मिट्टी धोना मतलब URLs, HTML tags और बाकी junk हटाना। Pieces में काटना है tokenization। Pieces को same size का बनाना है normalization, जैसे upper और lower case या spelling variants को ठीक करना। "
"लेकिन warning भी है। अगर आलू को ज़्यादा ज़ोर से छीलोगे, तो आधा आलू ही फेंक दोगे। Text में इसे कहते हैं meaning खो देना, और सबसे classic example है word not को delete कर देना। "
"तो preprocessing का golden rule है: text को clean करो, लेकिन कुछ भी important मत फेंको। ये sentence याद रखिए, क्योंकि लगभग हर exam scenario यही test करता है।",
# 5
"चलिए अपने patient से मिलते हैं। ये slides का एक real style WhatsApp message है। Sirrr, kal ka quiz cancel hai, तीन question marks, check, फिर university का link, hashtag NLP, at Ahmed, और कुछ रोने वाले emojis। "
"इसमें कितनी तरह की messiness है? पूरी छह। एक, case differences: QUIZ capital letters में है, लेकिन small letters वाला quiz भी same word है। "
"दो, elongation: sir में तीन r हैं, और तीन question marks हैं। तीन, emojis। यहाँ ध्यान दीजिए, emojis में emotion होता है। Crying face बताता है कि student परेशान है। "
"चार, एक URL, जो sentence के meaning में लगभग कुछ add नहीं करता। पाँच, hashtag और mention, hashtag NLP और at Ahmed। और छह, code mixing: English words के साथ Roman Urdu, जैसे kal ka और hai। "
"Exam में अगर messiness identify करने को कहा जाए, तो हमेशा message का exact हिस्सा quote कीजिए, बिल्कुल इस table की तरह।",
# 6
"ये है standard five step pipeline। Step one, clean: URLs, HTML tags और mentions हटाओ। Step two, normalize: case ठीक करो, elongation ठीक करो, और spelling variants को एक form में लाओ। "
"Step three, tokenize: text को sentences में और फिर words में तोड़ो। Step four, stop words: बहुत common words को optionally हटाओ। और step five, stem या lemma: हर word को उसकी base form में लाओ। "
"इस slide का सबसे important point: हर step optional है, और order matter करता है। आप आँख बंद करके पाँचों steps apply नहीं करते। Problem के हिसाब से steps चुनते हैं। "
"जैसे sentiment model के लिए word not बचाना ज़रूरी है, तो step four में बहुत careful रहना होगा। Search engine को readability की परवाह नहीं, तो वो step five में aggressively stem कर सकता है। "
"जब exam में pipeline design करने को कहा जाए, तो हमेशा बताइए कि हर step क्यों है, और वो उसी position पर क्यों है।",
# 7
"अब cleaning और normalization को detail में देखते हैं। Noise हटाने का मतलब है URLs, HTML tags और mentions delete करना। लेकिन smarter तरीका है इन्हें placeholders से replace करना, जैसे angle bracket URL, या angle bracket USER। "
"क्यों? क्योंकि placeholder ये information बचा लेता है कि यहाँ एक link था, बिना link की बेकार details रखे। Spam detection में message में link होना खुद एक बहुत strong signal हो सकता है। "
"Lowercasing से QUIZ, quiz और Quiz एक ही word बन जाते हैं, और vocabulary छोटी हो जाती है। लेकिन ध्यान रखिए: capital U S एक country है, और small us एक pronoun। Lowercasing के बाद दोनों एक जैसे हो जाते हैं। "
"Elongation fix करने से sirrrr बन जाता है sir, और पाँच question marks बन जाते हैं एक। और Roman Urdu में spelling variants बहुत common हैं। Acha, achha और achaa तीनों को एक form में लाना चाहिए। इसका कोई rule नहीं है, आपको अपने data के लिए एक lookup list बनानी पड़ती है।",
# 8
"Regular expressions, यानी regex, ऐसे patterns हैं जो text को describe करते हैं। Cleaning का गंदा काम regex ही करता है। इस pocket guide को example Room 12, call 0345 dash 1234567 के साथ पढ़ते हैं। "
"Backslash d का मतलब है कोई भी एक digit। Backslash d plus का मतलब है एक या ज़्यादा digits, तो ये 12, 0345 और 1234567 को पूरे numbers की तरह match करता है। Plus का मतलब हमेशा होता है, पिछली चीज़ एक या ज़्यादा बार। "
"Backslash w plus का मतलब है letters, digits या underscore से बना एक word। Backslash s एक whitespace character है, जैसे space। Square brackets में A से Z एक capital letter match करता है, यहाँ Room का R। "
"Caret symbol का मतलब है text की शुरुआत में, तो caret Room तभी match करेगा जब Room सबसे पहला word हो। Curly braces exact count देते हैं, तो backslash d curly 4, dash, backslash d curly 7 का मतलब है exactly चार digits, एक dash, और सात digits, यानी phone number। "
"और question mark पिछली चीज़ को optional बना देता है। तो h t t p s question mark, http और https दोनों को match करता है।",
# 9
"ये हैं slides के तीन cleaning patterns, और आपको इनका हर हिस्सा explain करना आना चाहिए। "
"पहला, URL pattern: h t t p s question mark, colon slash slash, backslash capital S plus। इसे ऐसे पढ़िए: letters http, फिर optional s, फिर colon slash slash, फिर एक या ज़्यादा non space characters। Capital S का मतलब है जो whitespace नहीं है, तो match तब तक चलता है जब तक URL किसी space पर खत्म न हो। "
"दूसरा, mention pattern: at sign, और उसके बाद backslash w plus, यानी एक या ज़्यादा word characters। ये at Ahmed को पकड़ता है। "
"तीसरा, elongation pattern। Round brackets में dot किसी भी एक character को capture करता है। Backslash 1 का मतलब है वही character दोबारा, और curly 2 comma का मतलब है दो या ज़्यादा बार और। यानी कुल मिलाकर एक character जो तीन या ज़्यादा बार repeat हो। "
"हम इसे backslash 1 से replace करते हैं, यानी उस character की सिर्फ एक copy। तो s i r r r बन जाता है sir। नीचे result देखिए: sir kal ka quiz cancel hai, check, URL, user।",
# 10
"अब अपना खुद का regex लिखते हैं, बिल्कुल slides के pair task की तरह। Task है Pakistani mobile numbers match करना, जो 0345 dash 1234567 की तरह भी लिखे होते हैं और बिना dash के 03451234567 की तरह भी। "
"Pieces में सोचिए। हर number zero three से शुरू होता है, तो वो हम सीधा लिख देते हैं। फिर network के दो और digits आते हैं, जैसे 45 या 12, तो backslash d, curly 2। "
"फिर dash, जो हो भी सकता है और नहीं भी। कौन सा symbol optional का मतलब देता है? Question mark। तो dash question mark। आखिर में exactly सात digits: backslash d, curly 7। "
"सब जोड़ दीजिए: zero three, backslash d curly 2, dash question mark, backslash d curly 7। इसे call 0312 dash 9876543 or 03001234567 पर test कीजिए, दोनों match होंगे। "
"दो exam tips। Regex को हमेशा real examples पर test कीजिए, क्योंकि जो pattern सही दिखता है वो अक्सर गलत निकलता है। और याद रखिए order matter करता है। Slide के code में lowercasing आखिर में हुई, तो capital वाला URL placeholder small url बन गया। वहाँ ये ठीक था, लेकिन आपको इसे notice करके mention करना चाहिए।",
# 11
"Step four है stop words। Stop words बहुत common words होते हैं जिनमें खुद का content कम होता है, जैसे the, is, a, of, और Urdu में hai, ka, ki, ke। "
"इन्हें हटाते क्यों हैं? इससे vocabulary छोटी होती है, models तेज़ होते हैं, और model content words पर focus करता है, जैसे quiz, cancel और late। "
"लेकिन यहाँ danger है, और examiners को ये बहुत पसंद है। Negation words जैसे not, no और nahi अक्सर stop word list में होते हैं। अगर आपने इन्हें हटा दिया, तो not good बन जाता है good। Meaning पूरा उल्टा हो जाता है। "
"सोचिए एक restaurant review system: the food was not good, बन जाता है, food good। अब आपका sentiment model complaint को तारीफ़ समझ रहा है। "
"spaCy में लगभग तीन सौ छब्बीस English stop words की built in list है। आप b t w जैसे words add कर सकते हैं, या not जैसे words remove कर सकते हैं। Words हमेशा lowercase में add कीजिए। "
"Rule: stop word list use करने से पहले हमेशा उसे देखिए, और अपने task के हिसाब से edit कीजिए।",
# 12
"ये है slides का class vote। Review कहता है: not bad at all, laughing emoji के साथ, but delivery was so late। कौन सा step sentiment को सबसे ज़्यादा नुकसान पहुँचाता है? "
"Option A, lowercasing। Capital SO बन जाता है small so। थोड़ा emphasis खो जाता है, लेकिन meaning बचा रहता है। Minor damage। "
"Option B, stop words हटाना। इससे not delete हो जाता है, साथ में at, all और but भी। पहला हिस्सा, not bad at all, जो असल में positive है, सिर्फ bad बन जाता है। तो model को दिखता है bad, delivery, late, जो पूरा negative है। ये सबसे बुरा है। "
"Option C, emojis हटाना। Laughing face बताता है कि इंसान relaxed है और मज़ाक कर रहा है, तो emotion भी खो जाता है। ये भी harmful है, और इसे mention करना अच्छा है। "
"Option D, stemming। Delivery बन जाता है d e l i v e r i। देखने में बुरा है, लेकिन meaning बचा रहता है। "
"तो answer है B। Stop words हटाना सबसे ज़्यादा damage करता है, क्योंकि ये negation को delete कर देता है।",
# 13
"हम कैसे prove करें कि preprocessing मदद कर रही है? हम vocabulary shrink measure करते हैं। लगभग बीस real messages लीजिए, names हटाकर। हर stage पर unique tokens गिनिए: raw text, lowercasing के बाद, stop words हटाने के बाद, और stemming के बाद। "
"Code में Python का set use होता है, क्योंकि set सिर्फ unique items रखता है, तो set की length ही vocabulary size है। "
"हर step vocabulary को छोटा करता है। लेकिन छोटी vocabulary तभी अच्छी है जब meaning बचा रहे। इसलिए experiment का दूसरा हिस्सा भी उतना ही important है: तीन messages चुनिए और हर step के बाद उन्हें पढ़िए। क्या meaning बचा? "
"Exam में अगर पूछा जाए कि आप pipeline को कैसे evaluate करेंगे, तो दोनों हिस्से बताइए: हर stage पर unique tokens गिनना, और कुछ examples पर manually meaning check करना।",
# 14
"अब एक पूरा scenario exam style में solve करते हैं। एक university helpdesk chatbot WhatsApp messages पढ़ता है और उन्हें एक sentiment model और एक FAQ search system को भेजता है। Pipeline design कीजिए और justify कीजिए। "
"Step one, clean। URL को URL placeholder से, mention को USER placeholder से, और phone number को PHONE placeholder से replace कीजिए। Placeholders क्यों? हम ये fact बचा लेते हैं कि link या number था, बेकार details हटा देते हैं, और student की privacy भी बचती है। "
"Step two, normalize। Lowercase कीजिए, sirrr को sir, तीन question marks को एक, और lookup list से acha और achha को एक form में लाइए। याद रखिए, आपके placeholders भी lowercase हो जाएँगे। "
"Step three, split नहीं, बल्कि असली tokenizer से tokenize कीजिए, ताकि punctuation और contractions अलग हो जाएँ। "
"Step four, stop words। हाँ, common words हटाइए, लेकिन list को edit कीजिए ताकि not, no और nahi बचे रहें। Message two में, portal nahi chal raha, अगर nahi हटा दिया तो बचेगा portal chal raha, यानी portal चल रहा है। बिल्कुल उल्टा meaning! Emojis भी रखिए, क्योंकि उनमें emotion है। "
"Step five। Porter जैसे stemmers सिर्फ English समझते हैं, और stemming या lemmatization दोनों में से कोई भी Roman Urdu नहीं समझता, तो या तो सिर्फ English words को lemmatize कीजिए, या ये step skip कीजिए। ये एक complete और justified answer है।",
# 15
"आखिर में एक recipe जो कोई भी preprocessing scenario solve कर दे। पहला, messiness identify कीजिए और exact text quote कीजिए: case, elongation, URLs, mentions, emojis, code mixing, numbers। "
"दूसरा, task identify कीजिए। Sentiment है, search है या spam detection? Task तय करता है कि कौन से steps safe हैं। Sentiment के लिए negation और emojis बहुत कीमती हैं। Search के लिए आप ज़्यादा aggressive हो सकते हैं। "
"तीसरा, पाँचों steps order में बताइए। हर step के लिए बताइए कि वो इस specific text के साथ क्या करता है, और क्यों। "
"चौथा, जो भी चीज़ pattern जैसी है, जैसे URLs, mentions या phone numbers, उसके लिए regex लिखिए और हर symbol explain कीजिए। "
"पाँचवाँ, dangers point out कीजिए: negation, emojis, U S versus us वाली problem, placeholder का lowercase हो जाना, और Roman Urdu। "
"और छठा, बताइए कि आप evaluate कैसे करेंगे: vocabulary shrink measure करके और real examples पर meaning check करके। "
"अगले lecture में हम tokenization और sentence segmentation को गहराई से पढ़ेंगे, और आप देखेंगे कि split असली tokenizer क्यों नहीं है। मिलते हैं अगले lecture में।",
]
