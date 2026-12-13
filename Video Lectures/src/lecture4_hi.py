SAY = [
# 1
"Lecture four में आपका स्वागत है। अब तक हमने text को tokens में तोड़ा और words को base forms में लाए। आज हम असली linguistic knowledge add करेंगे। "
"हम token attributes देखेंगे, coarse और fine grained tags के साथ part of speech tagging, dependency parsing और displaCy visualizer, सारे labels के साथ named entity recognition, noun chunks, और आखिर में Matcher और PhraseMatcher के साथ rule based matching। "
"पूरे lecture में हम एक running example use करेंगे: एक company जो solar energy investments की news monitor करती है।",
# 2
"ये है हमारा running example। एक energy consultancy हर दिन हज़ारों news articles पढ़ती है। एक typical sentence: Tesla announced on twenty July twenty twenty six that it will invest six million dollars in a solar power plant near Muzaffarabad, while the Pakistani government plans a second solar power project along the Indus River। "
"Consultancy जानना चाहती है कि कौन invest कर रहा है, यानी organisations; कहाँ, यानी places; कितना, यानी money; और कब, यानी dates। उसे solar power का हर mention भी चाहिए, चाहे वो किसी भी spelling में लिखा हो। "
"Part of speech tags, named entity recognition और Matcher बिल्कुल इन्हीं सवालों के जवाब देते हैं। इस lecture में जो भी मैं दिखाऊँगा, वो मैंने इसी text पर spaCy का small English model चलाकर check किया है।",
# 3
"spaCy Doc के हर token के पास बहुत सारे attributes होते हैं। Text original word है। Lemma underscore base form है। P O S underscore coarse part of speech है, Tesla के लिए ये PROPN है, यानी proper noun। "
"Tag underscore fine grained part of speech है, N N P, यानी singular proper noun। Shape underscore capitals और letters का pattern दिखाता है: capital X और उसके बाद small x, एक capitalised word के लिए। "
"Is alpha बताता है कि token सिर्फ letters से बना है या नहीं, और is stop बताता है कि वो stop word है या नहीं। "
"spaCy के अंदर speed के लिए tags integer hash values की तरह store होते हैं। Underscore वाले versions उन्हें vocab की मदद से वापस readable text में बदल देते हैं।",
# 4
"Part of speech tagging हर token को एक grammatical role देता है, जैसे noun, verb या adjective। ये simple dictionary lookup नहीं है। इसके लिए statistical modelling चाहिए, इसलिए spaCy context से role predict करने के लिए machine learning use करता है। जैसे, the के बाद आने वाला word आमतौर पर noun होता है। "
"एक ही word अलग roles निभा सकता है। The wind blows में wind noun है। Wind the clock में ये verb है। "
"Notebooks का famous example है read। I read books on NLP में spaCy present tense guess करता है। I read a book on NLP में past tense guess करता है, क्योंकि present में आप आमतौर पर कहेंगे, I am reading a book। सिर्फ एक word, a, ने prediction बदल दिया! "
"Tags के दो levels हैं। Coarse tags broad class देते हैं, जैसे noun, verb या adjective। Fine grained tags ज़्यादा detail देते हैं, जैसे plural noun, past tense verb, या superlative adjective।",
# 5
"ये हैं वो coarse grained tags जो आपको आने चाहिए। ADJ है adjective, जैसे big या first। ADP है adposition, जो English में preposition होता है, जैसे in, to या during। ADV है adverb, जैसे very या tomorrow। AUX है auxiliary verb, जैसे is, has या will। "
"C CONJ है coordinating conjunction: and, or, but। DET है determiner: a, an, the। INTJ है interjection, जैसे ouch या hello। NOUN common noun है। "
"NUM है numeral। PART है particle, जैसे apostrophe s या not। PRON है pronoun। PROPN है proper noun, यानी नाम जैसे Mary या London। PUNCT है punctuation। S CONJ है subordinating conjunction, जैसे if, while या that। SYM है symbol, जैसे dollar या percent, और smiley भी। VERB है verb। "
"आखिर में, X का मतलब है other, जैसे random gibberish, और SPACE extra spaces के लिए है।",
# 6
"Fine grained tags detail add करते हैं। N N singular noun है और N N S plural। N N P singular proper noun है। J J adjective है, J J R comparative, और J J S superlative: good, better, best। "
"V B base verb है, V B D past tense, V B G i n g form, और V B Z third person present, जैसे eats। R B adverb है, और I N preposition या subordinating conjunction। "
"हमारे article के लिए spaCy ने असल में ये दिया। Tesla है PROPN, N N P। Announced है VERB, V B D, past tense। Invest है VERB, V B, base form, क्योंकि वो will के बाद आता है। Dollar sign है SYM। "
"Pakistani adjective, यानी J J, tag हुआ, क्योंकि वो government को describe करता है। Second भी यहाँ adjective है। Plans verb है, V B Z। और while subordinating conjunction है।",
# 7
"Parser एक dependency parse बनाता है। ये दिखाता है कि sentence के words कैसे जुड़े हैं, कौन सा word किस पर depend करता है, और हर arrow पर एक label होता है, जैसे subject के लिए n subj, या direct object के लिए d obj। "
"इसे देखने के लिए spaCy में displaCy नाम का built in visualizer है। Style equals dep से ये dependency tree बनाता है। Style equals ent से ये named entities को colour में highlight करता है। "
"आप compact mode, colours, background, font और words के बीच की distance जैसे options बदल सकते हैं। Jupyter notebook के बाहर, displacy serve picture को आपके browser में web page की तरह दिखाता है। "
"spaCy count by से ये भी गिन सकता है कि Doc में हर part of speech tag, fine tag या dependency label कितनी बार आया। "
"Real world: एक travel chatbot जो पढ़ता है, book a flight from Lahore to Dubai, parse से जानता है कि Lahore origin है और Dubai destination, क्योंकि from और to अलग अलग places से जुड़े हैं।",
# 8
"Named entity recognition context की एक और layer add करता है। ये text के ऐसे spans ढूँढता है जो real world चीज़ों के नाम हैं, जैसे लोग, organisations, जगहें, dates और पैसा, और हर एक को एक label देता है। "
"Entities कई tokens की हो सकती हैं। Hong Kong दो tokens है। Six million dollars तीन tokens है: dollar, six और million। The Indus River तीन tokens है। "
"हर entity के पास उसका text, label, और start और end positions होती हैं, tokens में भी और characters में भी। "
"हमारे article में spaCy ने ये ढूँढा। Tesla, O R G। Twenty July twenty twenty six, DATE। Six million dollars, MONEY। Muzaffarabad, G P E। Pakistani, N O R P, यानी nationality। Second, ORDINAL। The Indus River, L O C। Four hours, TIME, और Asia, L O C। "
"Consultancy को बिल्कुल यही चाहिए था: कौन, कहाँ, कितना और कब।",
# 9
"ये हैं सारे अठारह labels। Person: लोग, fictional भी। N O R P: nationalities, religious या political groups, जैसे Pakistani। FAC: facilities जैसे buildings, airports और bridges। O R G: companies, agencies और institutions। "
"G P E: geopolitical entities, यानी countries, cities और states। L O C: बाकी locations, जैसे पहाड़, नदियाँ और continents। Difference पर ध्यान दीजिए: Muzaffarabad एक city है, तो G P E। Indus River कोई political area नहीं है, तो L O C। "
"Product: objects, vehicles और foods। Event: named hurricanes, wars और sports events। Work of art: books और songs के titles। Law: named legal documents। Language: कोई भी named language। "
"Date, dates और periods के लिए। Time, एक दिन से छोटी किसी भी चीज़ के लिए। Percent, money और quantity। Ordinal, जैसे first और second। और cardinal, उन numbers के लिए जो किसी और type में fit नहीं होते।",
# 10
"NER एक statistical model है, तो इससे गलतियाँ हो सकती हैं। Course notebook में एक sentence में spaCy ने Tesla को company नहीं पहचाना। हम क्या कर सकते हैं? "
"Fix one: हाथ से एक Span बनाइए। Token zero से token one तक का Span, label O R G के साथ, और उसे doc की entities में add कीजिए। "
"Fix two, जो बेहतर scale करता है: PhraseMatcher से text में उस नाम का हर occurrence ढूँढिए, और हर match को O R G span की तरह add कीजिए। इस तरह हर article का हर Tesla label हो जाएगा। "
"Side note, spaCy के पुराने versions में एक known bug था जिसमें कुछ line breaks G P E tag हो जाते थे। "
"Real world: एक bank का news monitor कभी Meezan या H B L को organisation के तौर पर miss नहीं कर सकता। सारे bank names की list वाला PhraseMatcher ये guarantee करता है, model चाहे जो भी predict करे।",
# 11
"Noun chunks base noun phrases होते हैं: एक noun और उसे describe करने वाले words। जैसे, a solar power plant, या the Pakistani government। "
"ये nested या overlap नहीं हो सकते, और इनमें prepositional phrases या relative clauses शामिल नहीं होते। "
"हर chunk का एक root होता है, यानी main noun जो उसे बाकी sentence से जोड़ता है, root का dependency label, और root का head word। "
"Important difference: noun chunks parser से आते हैं, जबकि entities N E R component से आती हैं। और sentences की तरह, noun chunks भी generator से बनते हैं। "
"हमारे article में spaCy ने ढूँढा: a solar power plant, root plant; the Pakistani government, root government; a second solar power project, root project; और the Indus River, root River।",
# 12
"कभी कभी हमें ऐसे phrases ढूँढने होते हैं जो हमारे खुद के बनाए patterns follow करते हैं। spaCy का Matcher एक super powered regex जैसा है जो tokens समझता है। "
"एक pattern dictionaries की list है, हर token के लिए एक dictionary। हर dictionary token का text और उसके annotations, जैसे part of speech या lemma, check कर सकती है। कई patterns एक नाम share कर सकते हैं, और हर match एक match ID देता है, जो pattern name का hash है, साथ में start और end token positions। "
"Notebook का SolarPower example देखिए। Pattern one: एक single token जिसका lowercase form solarpower है। Pattern two: दो tokens, solar फिर power। Pattern three: solar, फिर कोई भी punctuation token, फिर power, जो solar hyphen power को पकड़ता है। "
"क्योंकि हम LOWER use कर रहे हैं, capital Solar Power भी match होता है। और याद रखिए, single space token नहीं है, तो solar power बस दो tokens हैं जिनके बीच कुछ नहीं। "
"तीनों patterns एक नाम, SolarPower, के नीचे add होते हैं, तो consultancy को हर spelling एक ही list में मिलती है।",
# 13
"O P key quantifiers add करती है, बिल्कुल regex की तरह। Exclamation का मतलब negate: token zero बार match होना चाहिए। Question mark का मतलब optional, zero या एक बार। Plus का मतलब एक या ज़्यादा। Star का मतलब zero या ज़्यादा। "
"Star से एक pattern, pattern two और three दोनों की जगह ले सकता है: solar, फिर zero या ज़्यादा punctuation tokens, फिर power। ये solar power, solar hyphen power, और solar double hyphen power भी पकड़ता है। "
"आप बहुत सारे attributes पर match कर सकते हैं: exact text के लिए ORTH, LOWER, LENGTH, is alpha, is digit, is punct, is stop, like num, like url, like email, P O S, TAG, D E P, LEMMA, SHAPE, और entity label के लिए ENT TYPE। "
"एक खाली dictionary wildcard है, यानी कोई भी token। तो hash के बाद एक खाली dictionary hashtags ढूँढती है। "
"आखिर में एक trap। आप सोचेंगे कि lemma power पर match करने से solar powered पकड़ा जाएगा। लेकिन adjective powered का lemma powered ही है, power नहीं। इसलिए explicit token patterns अक्सर ज़्यादा safe होते हैं।",
# 14
"दूसरा tool है PhraseMatcher। Token patterns लिखने के बजाय, आप इसे बस phrases की एक list देते हैं, जैसे notebook के voodoo economics और supply side economics। Phrases Doc objects में बदल जाते हैं और text से match होते हैं। "
"लंबी terminology lists के लिए ये Matcher से कहीं ज़्यादा efficient है। "
"किसी match का context देखने के लिए उसके आसपास tokens का बड़ा slice लीजिए, जैसे पाँच tokens पहले और पाँच बाद, या वो sentence ढूँढिए जिसमें match है। "
"तो कब कौन सा use करें? Matcher तब use कीजिए जब आपको token rules चाहिए, जैसे part of speech, lemma, shape या quantifiers। जैसे, solar, फिर optional punctuation, फिर power। "
"PhraseMatcher तब use कीजिए जब आपके पास terms की fixed list हो, जैसे आठ सौ energy policy terms, सारे bank names, या hospital के सारे drug names।",
# 15
"ये है इस area के किसी भी question की recipe। एक, entities के लिए हर एक को उसके label के साथ list कीजिए, और tricky pairs पर ध्यान दीजिए: G P E versus L O C, nationalities के लिए N O R P, ordinal versus cardinal, और date versus time। "
"दो, multi token entities explain कीजिए। तीन, अगर model कोई entity miss करे, तो उसे manual Span से fix कीजिए, या हर occurrence के लिए PhraseMatcher से। "
"चार, part of speech के लिए coarse और fine दोनों tags दीजिए, और context से ambiguity explain कीजिए, जैसे read, wind या meeting। "
"पाँच, Matcher के लिए हर token की एक dictionary लिखिए, LOWER, is punct और O P use करते हुए, और lemma trap से बचिए। छह, लंबी term lists के लिए PhraseMatcher use कीजिए, और context बड़े slice या sentence से दिखाइए। "
"और सात, displaCy style dep tree बनाता है, और style ent entities highlight करता है। आखिरी lecture में हम text classification के लिए machine learning और classification metrics पढ़ेंगे।",
]
