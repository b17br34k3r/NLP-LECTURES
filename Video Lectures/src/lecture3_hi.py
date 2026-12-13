SAY = [
# 1
"Lecture three में आपका स्वागत है। आज हम सीखेंगे कि words को base form में कैसे लाया जाता है। इसके दो तरीके हैं: stemming, जो letters काटता है, और lemmatization, जो dictionary use करता है। "
"हम Porter stemmer को detail में पढ़ेंगे, उसका measure m और उसके पाँच steps, फिर Snowball stemmer, फिर lemmatization। फिर हम सबसे common exam question का जवाब देंगे: stemming या lemmatization, कौन सा और कब? आखिर में spaCy में stop words पूरे करेंगे।",
# 2
"हम words को reduce करते ही क्यों हैं? Boat, boats, boater और boating देखिए। चार अलग strings, लेकिन idea लगभग एक। Reduction के बिना model इन्हें चार unrelated words समझता है, और उसे हर एक को अलग से सीखना पड़ता है। "
"अगर हम इन्हें एक base form में ले आएँ, तो vocabulary छोटी होती है और matching बेहतर होती है। "
"Real world example: आप university library catalogue में boating search करते हैं। एक अच्छा search engine वो books भी दिखाता है जिनमें boat या boats है, क्योंकि उसने इन सबको एक ही stem में reduce कर दिया। "
"Online store पर भी ऐसा ही है। Running shoes का search run shoe नाम वाला product भी ढूँढना चाहिए। Stemming इसी काम के लिए है।",
# 3
"Stemming किसी word से prefixes और suffixes हटाकर उसकी root form निकालता है, जिसे stem कहते हैं। ये थोड़ा crude तरीका है। ये बस आखिर से letters काटता जाता है जब तक stem न मिल जाए। "
"ज़्यादातर cases में ये ठीक काम करता है, लेकिन English में बहुत exceptions हैं जहाँ ज़्यादा sophisticated process चाहिए। "
"Important fact: spaCy में कोई stemmer नहीं है। उसके developers ने पूरी तरह lemmatization पर depend करना चुना। इसलिए stemming के लिए हम NLTK पर जाते हैं, जो हमें Porter stemmer और Snowball stemmer देता है। "
"एक careful point। Slides कहती हैं कि running, ran और runner का idea run है। Idea के तौर पर ये सही है। लेकिन जब मैंने असल में Porter stemmer चलाया, तो सिर्फ running बना run। Ran, ran ही रहा, और runner, runner ही रहा, क्योंकि stemmer सिर्फ endings काटता है और ran जैसी irregular forms handle नहीं कर सकता। Lemmatizer कर सकता है: ran का lemma run है। Exam में ये difference बताना बहुत अच्छा point है।",
# 4
"Porter stemmer को Martin Porter ने 1980 में develop किया था। ये सबसे common और सबसे effective stemming tools में से एक है। ये खास तौर पर English पर focus करता है और rules का एक set use करता है। "
"Algorithm में word reduction के पाँच phases हैं, और हर phase के अपने mapping rules हैं। "
"एक key detail। Rules के एक set में से सिर्फ एक rule apply होता है, वो जिसका matching suffix सबसे लंबा हो। Caresses लीजिए। ये s s e s पर भी खत्म होता है, और सिर्फ s पर भी। दोनों rules match कर सकते हैं। "
"लेकिन s s e s लंबा suffix है, तो वो rule जीतता है, और s s e s बन जाता है s s। Result है caress। Cares नहीं, और caresse भी नहीं। ये example याद रखिए, ये textbook वाला है।",
# 5
"कोई suffix हटाया जा सकता है या नहीं, ये तय करने के लिए Porter word की structure देखता है। वो हर word को consonants, यानी C, और vowels, यानी V, के pattern की तरह देखता है। कोई भी word ऐसे लिखा जा सकता है: optional consonant group, फिर कुछ vowel consonant pairs, फिर optional vowel group। "
"उन vowel consonant pairs की गिनती को measure, यानी m, कहते हैं। मोटे तौर पर m बताता है कि stem कितना लंबा है। "
"जैसे tree है consonant consonant vowel vowel। कोई vowel के बाद consonant नहीं है, तो m zero है। Trouble में एक vowel consonant group है, तो m one है। Oaten में दो हैं, तो m two है। "
"ये क्यों matter करता है? बहुत से rules तभी चलते हैं जब m zero से बड़ा हो, या one से बड़ा हो। इससे छोटे words बचते हैं। इसके बिना sing जैसा word कटकर s बन सकता था। Measure कहता है कि stem बहुत छोटा है, इसे छोड़ दो।",
# 6
"ये हैं पाँच steps। Step one के तीन sub steps हैं। Step one a plural endings हटाता है। S S E S बनता है S S, I E S बनता है I, और single S drop होता है। तो caresses बनता है caress, ponies बनता है p o n i, और boats बनता है boat। "
"Step one b past tense और progressive endings handle करता है। E E D बनता है E E, और E D या I N G हटते हैं अगर बचे हुए stem में vowel हो। तो plastered बनता है plaster, और boating बनता है boat। "
"Step one c, अगर stem में vowel हो तो आखिरी Y को I में बदलता है। Happy बनता है h a p p i। "
"Step two लंबे suffixes हटाता है, जैसे A T I O N A L, जो बनता है A T E। Relational बनता है relate। "
"Step three, I C A T E, F U L और N E S S जैसे suffixes handle करता है। Hopeful बनता है hope। "
"Step four, A L, A N C E, E R, A B L E और M E N T जैसे suffixes हटाता है, लेकिन सिर्फ तब जब m one से बड़ा हो। Adjustment बनता है adjust। "
"Step five tidy up करता है। आखिरी E हटाता है और double L को single करता है, फिर से m के basis पर। "
"Note: आपकी slide का text इन्हें थोड़ा अलग group करता है, लेकिन idea वही है: पहले plurals और tenses, बीच में लंबे suffixes, आखिर में tidy up।",
# 7
"Porter के advantages। ये fast और simple है, क्योंकि rule based है, तो बहुत बड़ी मात्रा में text process कर सकता है। और information retrieval के लिए बहुत effective है: search engines किसी word की अलग अलग forms match कर पाते हैं। "
"Limitations। पहली, over stemming। Algorithm कभी कभी बहुत aggressively काटता है, और ऐसे stems बनाता है जो real words नहीं हैं। Happily बनता है h a p p i l i, easily बनता है e a s i l i, और was बनता है w a। "
"दूसरी, ये language specific है। Original algorithm सिर्फ English के लिए बना था, और बिना बदलाव के दूसरी languages पर काम नहीं करता। Roman Urdu? बिल्कुल नहीं। "
"तीसरी, ये meaning ignore करता है। Noun वाला meeting, जैसे the meeting was long, और verb वाला meeting, जैसे we are meeting today, दोनों बन जाते हैं meet। "
"Over stemming की definition बिल्कुल box में लिखे तरीके से याद कीजिए।",
# 8
"Snowball stemmer। Interesting fact: Snowball असल में एक stemming language का नाम है, जिसे भी Martin Porter ने develop किया। Algorithm को ज़्यादा सही तौर पर English stemmer, या Porter two कहते हैं। "
"ये original Porter stemmer से logic और speed दोनों में थोड़ा बेहतर है। "
"मैंने दोनों stemmers को real words पर चलाया। Fairly: Porter देता है f a i r l i, Snowball देता है fair। Generously: Porter देता है g e n e r, Snowball देता है generous। Was: Porter देता है w a, Snowball उसे was ही छोड़ता है। "
"लेकिन ये perfect नहीं है। Happily दोनों में h a p p i l i ही है, और studies दोनों में s t u d i। तो Snowball बेहतर है, लेकिन है तो stemmer ही, बिना dictionary के letters काटता है।",
# 9
"Lemmatization letters काटने से आगे जाता है। ये language की पूरी vocabulary, यानी dictionary, देखता है और हर word का morphological analysis करता है। Result होता है lemma, यानी असली dictionary base form। "
"Was का lemma be है। Mice का lemma mouse है। Ran का lemma run है। और adjective के तौर पर better का lemma good है। Stemmer ये कभी नहीं कर सकता, क्योंकि काटने के लिए letters ही नहीं हैं। "
"Lemmatization part of speech भी use करता है, जो वो आसपास के words देखकर तय करता है। The meeting was long में meeting noun है, तो उसका lemma meeting ही रहता है। We are meeting today में ये verb है, तो lemma है meet। "
"लेकिन lemmatization words को synonyms से replace नहीं करता। Enormous, big नहीं बनता, और automobile, car नहीं बनता। Eighteen, eighteen ही रहता है, eight नहीं बनता। "
"क्योंकि lemmatization stemming से कहीं ज़्यादा informative है, spaCy ने सिर्फ lemmatization offer करना चुना।",
# 10
"ये है slides की comparison table। Studies: Porter देता है s t u d i, जो non word है। spaCy का lemma है study। "
"Running: दोनों देते हैं run। Universities: Porter देता है u n i v e r s, spaCy देता है university। Better: Porter इसे बदल नहीं सकता, काटने को कुछ है ही नहीं, तो better ही रहता है। spaCy जानता है कि lemma good है। और was: Porter देता है w a, spaCy देता है be। "
"Summary line: stemming rules से endings काटता है, तो fast है, लेकिन non words बनाता है। Lemmatization dictionary और part of speech use करता है, तो slower है, लेकिन हमेशा real words देता है।",
# 11
"अब सबसे important decision। Stemming तब use कीजिए जब speed matter करे, जैसे बड़े data पर search engine, जब tokens कोई नहीं पढ़ता, और जब आपको सिर्फ related forms को group करना है। "
"Lemmatization तब use कीजिए जब meaning और readability matter करें, जब words इंसानों को दिखाए जाएँगे, और जब आपके पास part of speech tags available हों। "
"Real world decisions। पचास लाख records वाला library search engine: stemming use कीजिए। ये fast है, और users को stems कभी नहीं दिखते, उन्हें सिर्फ matching books दिखती हैं। "
"Students को key terms दिखाने वाला study chatbot: lemmatization use कीजिए, क्योंकि student को study दिखना चाहिए, s t u d i नहीं। "
"और acha या nahi जैसे Roman Urdu words के लिए: कोई भी tool इन्हें नहीं समझता। Week eight से transformers अपने tokenizers लाएँगे जो इसे handle कर सकते हैं।",
# 12
"spaCy में stop words। spaCy में लगभग तीन सौ छब्बीस English stop words की built in list है। हर token का एक attribute होता है is underscore stop, जो true या false होता है। "
"आप कोई word add कर सकते हैं, जैसे b t w। उसे हमेशा lowercase में add कीजिए, क्योंकि vocabulary में जाने से पहले words lowercase हो जाते हैं। आप कोई word remove भी कर सकते हैं, जैसे beyond, या sentiment task के लिए not और no। "
"Code दोनों दिखाता है। आप word को default list में add या remove करते हैं, और vocab entry पर is stop flag भी set करते हैं। "
"Real world: एक product review analyser जो not हटा दे, वो battery not good को battery good पढ़ेगा, और एक complaint को five star review बना देगा।",
# 13
"चलिए एक scenario solve करते हैं। एक software house एक library corpus से दो products बनाता है। System A एक fast search engine है, System B एक study chatbot है जो students को key terms दिखाता है। "
"पहले table भरते हैं। Caresses: तीनों में caress। Ponies: stemmers देते हैं p o n i, एक non word, जबकि lemma है pony। Happily: stemmers देते हैं h a p p i l i, lemma happily ही रहता है। Fairly: Porter देता है f a i r l i, Snowball देता है fair, और lemma है fairly। "
"Ran: stemmers ran को नहीं बदलते, सिर्फ lemmatizer जानता है कि ये run है। Was: Porter देता है w a, Snowball was ही छोड़ता है, और lemma है be। Meeting: दोनों stemmers noun हो या verb, meet देते हैं, लेकिन lemmatizer noun के लिए meeting और verb के लिए meet देता है। Mice: सिर्फ lemmatizer देता है mouse। "
"Stars over stemming mark करते हैं। फिर recommendation: System A को stemming use करनी चाहिए, क्योंकि ये fast है और users stems नहीं देखते। System B को lemmatization use करनी चाहिए, क्योंकि students को real, readable words चाहिए।",
# 14
"ये है किसी भी stemming या lemmatization question की recipe। एक, हर word के लिए stem और lemma दोनों दीजिए, और over stemming mark कीजिए। "
"दो, was, ran, mice और better जैसी irregular forms point out कीजिए, जिन्हें सिर्फ lemmatization handle कर सकता है। तीन, ऐसे words point out कीजिए जिनकी base form part of speech पर depend करती है, जैसे meeting या saw। "
"चार, decision चार criteria से लीजिए: speed, readability, part of speech tags available हैं या नहीं, और irregular forms। "
"पाँच, बताइए कि spaCy सिर्फ lemmatize करता है, तो stemming NLTK के Porter या Snowball से होती है। और छह, बताइए कि कोई भी tool Roman Urdu नहीं समझता। "
"अगला lecture: part of speech tagging, named entity recognition, noun chunks, displaCy और rule based matching। मिलते हैं।",
]
