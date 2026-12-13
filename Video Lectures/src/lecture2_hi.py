SAY = [
# 1
"Lecture two में आपका स्वागत है। आज हम दो tools देखेंगे, spaCy और NLTK, और फिर किसी भी NLP system के दो सबसे important पहले steps: tokenization, जो text को words में तोड़ता है, और sentence segmentation, जो text को sentences में तोड़ता है। "
"हम देखेंगे कि Python का split function असली tokenizer क्यों नहीं है, spaCy के चार tokenization rules सीखेंगे, यानी prefix, suffix, infix और exception, एक पूरा example step by step trace करेंगे, और आखिर में समझेंगे कि sentence splitting जितना दिखता है उससे ज़्यादा मुश्किल क्यों है।",
# 2
"दोनों libraries को compare करते हैं। spaCy एक open source NLP library है जो 2015 में release हुई। इसे common algorithms के सबसे efficient implementation के साथ NLP tasks handle करने के लिए बनाया गया है। "
"ज़्यादातर tasks के लिए spaCy में सिर्फ एक method होता है, जो उस वक्त का सबसे efficient algorithm है। इससे ये तेज़ है, लेकिन आप कोई दूसरा algorithm choose नहीं कर सकते। "
"NLTK, यानी natural language toolkit, 2001 में release हुआ, तो ये काफ़ी पुराना है। इसमें हर task के लिए कई methods हैं, तो आप choose कर सकते हैं, लेकिन इसके implementations कम efficient और slower हैं। "
"spaCy में कुछ gaps हैं। इसमें sentiment analysis का कोई pre built model नहीं है, और कोई stemmer ही नहीं है, ये सिर्फ lemmatization करता है। NLTK में sentiment tools और Porter और Snowball stemmers हैं। "
"इसलिए इस course में हम spaCy को main tool की तरह use करते हैं, और जहाँ आसान हो वहाँ NLTK पर switch करते हैं। एक real world analogy: spaCy एक fast automatic car जैसा है जिसमें एक ही gearbox है, और NLTK एक workshop है जो tools से भरी है। काम के हिसाब से सही tool use कीजिए।",
# 3
"जब आप spaCy के n l p object को text देते हैं, जो कि loaded language model है, तो text एक processing pipeline से गुज़रता है। "
"Tokenizer हमेशा सबसे पहले चलता है और text को tokens में तोड़ता है। फिर tagger part of speech tags add करता है। Parser dependency labels, sentence boundaries और noun chunks add करता है। Named entity recognizer लोगों, जगहों, पैसे वगैरह को ढूँढता है। और lemmatizer base forms add करता है। "
"इसका result होता है एक Doc object, जिसमें processed text होता है, यानी सारे annotations के साथ tokens का sequence, और original text भी बचा रहता है। "
"Token text का एक piece है। Span एक Doc का slice है, एक start token से लेकर end token तक, लेकिन end token शामिल नहीं। और Vocab सारे words का एक shared store है, जहाँ text values को memory बचाने और speed के लिए hash numbers की तरह रखा जाता है। "
"Components को disable, add या reorder किया जा सकता है, और ये बात इसी lecture में आगे sentence splitting customize करते वक्त important होगी।",
# 4
"Tokenization का मतलब है original text को छोटे component pieces में तोड़ना, जिन्हें tokens कहते हैं। Tokens words, punctuation marks, numbers या symbols हो सकते हैं। "
"ध्यान दीजिए कि tokens original text के ही pieces हैं। इस stage पर stems या lemmas में कोई conversion नहीं होता, और organizations, places या money के बारे में कुछ नहीं होता। वो pipeline में बाद में आता है। "
"Tokens एक Doc के basic building blocks हैं। Meaning समझने में जो भी मदद करता है, वो tokens और उनके आपसी relationships से ही निकलता है। "
"एक Doc में tokens की संख्या fixed होती है। आप index से token पढ़ सकते हैं या slice ले सकते हैं, लेकिन token को reassign नहीं कर सकते। "
"Real world example देखिए। Google Search को मिलता है, don't miss Pakistan's match at nine thirty। अगर Pakistan apostrophe s एक ही token रहा, तो ये कभी Pakistan वाले pages से match नहीं होगा। Tokenizer इसे Pakistan और apostrophe s में तोड़ता है, तो match काम करता है।",
# 5
"अब slides का famous example। Input: don't text me at nine thirty, I'm in doctor Khan's class। "
"अगर हम split use करें, तो ये सिर्फ spaces पर काटता है। हमें मिलता है don't एक piece, nine thirty के साथ चिपका हुआ comma, I'm, dot के साथ doctor, Khan's, और full stop के साथ चिपका हुआ class। "
"spaCy जैसा असली tokenizer देता है: do, n apostrophe t, text, me, at, nine thirty, comma, I, apostrophe m, in, dot के साथ doctor, Khan, apostrophe s, class, और full stop। "
"ये क्यों matter करता है? क्योंकि split के साथ dot वाला class और बिना dot वाला class दो अलग vocabulary entries बन जाते हैं, तो model इन्हें अलग words समझता है। "
"Negation n apostrophe t, don't के अंदर छुपा रहता है, तो sentiment model उसे देख नहीं पाता। Khan कभी name की तरह match नहीं होता क्योंकि वो apostrophe s से चिपका है। "
"लेकिन देखिए tokenizer smart भी है। उसे पता है कि dot वाला doctor एक abbreviation है, इसलिए dot को साथ रखता है। जैसा slides कहती हैं, tokenizer careful rules का एक set है, कोई जादू नहीं।",
# 6
"spaCy का tokenizer पहले text को whitespace पर तोड़ता है। फिर हर piece को दोनों तरफ़ से special characters के लिए check करता है, चार तरह के rules से। "
"Prefix शुरुआत का character या characters होता है, जैसे dollar sign, opening bracket या opening quote। Dollar six में dollar sign prefix है और अलग token बन जाता है। "
"Suffix आखिर में होता है, जैसे k m, closing bracket, comma, full stop, exclamation mark या closing quote। Five k m में k m suffix है, तो मिलता है five और k m। "
"Infix बीच में होता है, जैसे hyphen, double hyphen, slash या ellipsis। "
"Exception एक special case rule है। ये एक string को कई tokens में तोड़ सकता है, जैसे let's को let और apostrophe s में। या ये किसी token को टूटने से रोक सकता है, जैसे U dot S dot या street वाला S t dot, जो dots होने के बावजूद पूरे रहते हैं। "
"Exam में इन चारों को एक एक example के साथ explain करना बहुत common question है। ये table याद कर लीजिए।",
# 7
"चलिए slides का example trace करते हैं: quote, we're moving to L A, exclamation, close quote। "
"Step one, whitespace पर split। हमें चार pieces मिलते हैं: quote we're, moving, to, और L A exclamation quote। "
"Step two, पहले piece की शुरुआत check कीजिए। Opening quote एक prefix है, तो वो अलग हो जाता है। "
"Step three, we're एक exception rule से match होता है, तो वो we और apostrophe r e में टूट जाता है। "
"Step four, आखिरी piece का end देखिए। Closing quote एक suffix है, उसे अलग कीजिए। Exclamation mark भी suffix है, उसे भी अलग कीजिए। "
"अब बचता है L dot A dot। आखिरी dot suffix जैसा दिखता है, लेकिन L dot A dot exception list में है, तो वो पूरा रहता है। "
"Final tokens हैं: quote, we, apostrophe r e, moving, to, L A, exclamation mark, quote। आठ tokens। Exam में इस table की तरह हर step दिखाइए।",
# 8
"यहाँ summary है कि spaCy किसे साथ रखता है और किसे तोड़ता है। Dollar three fifty बनता है dollar और three point five zero। Dollar prefix है, लेकिन number के अंदर का dot साथ रहता है, क्योंकि वो number का हिस्सा है। "
"Five k m बनता है five और k m। Units अलग हो जाती हैं। Email address जैसे info at news dot p k, या कोई website, एक ही token रहता है, क्योंकि email या URL के अंदर का punctuation उसी का हिस्सा है। "
"Isn't बनता है is और n apostrophe t, यानी root verb और negation। Snail hyphen mail hyphen पर टूटता है, जो infix है। Known abbreviations जैसे U S, S t और doctor पूरे रहते हैं। "
"और एक detail: एक single space token नहीं है, लेकिन दो या ज़्यादा spaces का run एक token बन जाता है। "
"मैंने इन्हें खुद spaCy पर check किया। जैसे, the trip costs dollar three fifty per five k m से मिलता है dollar, three fifty, per, five, k m।",
# 9
"Sentence segmentation, या sentence splitting, text को sentences में बाँटता है। आप सोचेंगे, बस full stops पर split कर दो। लेकिन ये बहुत जगह fail होता है। "
"Doctor Khan arrived। ये एक sentence है या दो? Doctor के बाद का dot sentence का end नहीं है। "
"Decimals: my G P A is three point five this semester। Three point five का dot sentence end नहीं है। "
"Abbreviations जैसे e g, etc, U S और B S c, सबमें dots हैं। "
"Urdu अपने sentences को अपने mark से खत्म करती है, जिसे खत्मा कहते हैं, English full stop से नहीं। और WhatsApp messages में अक्सर कोई punctuation ही नहीं होता, सिर्फ new lines। "
"तो slides का ये sentence याद रखिए: full stop एक hint है, rule नहीं। Sentence tokenizers exceptions को सीखते हैं या encode करते हैं। "
"Real world example: अगर कोई news summarizer doctor Khan arrived को दो sentences में तोड़ दे, तो summary टूट जाती है, जिसमें एक sentence सिर्फ word doctor होता है।",
# 10
"spaCy sentences कैसे handle करता है? कुछ tokens को sentence की शुरुआत mark किया जाता है, और sentences आपको doc dot sents से मिलते हैं। "
"Doc dot sents एक generator है। मतलब sentences तब तक नहीं बनते जब तक आप उन्हें माँगें नहीं। इसलिए आप सीधे sentence number two नहीं माँग सकते। पहले उसे list में convert कीजिए, फिर index one लीजिए। "
"हर sentence एक Span है, जो original Doc में बस एक start pointer और एक end pointer है। कोई text copy नहीं होता। "
"By default, spaCy sentence boundaries dependency parse और end of sentence punctuation से तय करता है। "
"अगर आपको custom rule चाहिए, जैसे हर semicolon के बाद नया sentence शुरू हो, तो आपको अपना component pipeline में parser से पहले add करना होगा। "
"क्यों? क्योंकि parse होने के बाद spaCy sentence starts बदलने से मना कर देता है, ताकि data inconsistent न हो। Parser के results sentence boundaries पर depend करते हैं। "
"और आप rules को पूरी तरह replace भी कर सकते हैं। जैसे अगर file की हर line एक tweet है, तो सिर्फ line breaks पर split कीजिए।",
# 11
"अब एक scenario solve करते हैं। एक start up news summarizer बनाता है और ये paragraph test करता है: doctor Khan's team, brackets में U S, said, we're moving to L A। The fee is three dollars fifty, semicolon, my G P A is three point five। Contact info at news dot p k। "
"Question one: split on full stop कहाँ fail होता है? Doctor के बाद, U S के अंदर, L A के अंदर, three fifty के अंदर, three point five के अंदर, और news dot p k के अंदर। छह गलत splits। "
"Question two: spaCy money और email को कैसे tokenize करता है? Dollar prefix है, three fifty साथ रहता है क्योंकि dot number का हिस्सा है। Email एक token रहता है। "
"Question three: team को हर semicolon के बाद नया sentence चाहिए। एक custom component लिखिए जो semicolon के बाद वाले token को sentence start mark करे, और उसे parser से पहले रखिए, क्योंकि parsing के बाद spaCy sentence starts नहीं बदलेगा। "
"Question four: tweets की file के लिए, जहाँ हर line एक tweet है, sentence rules पूरी तरह replace कीजिए और सिर्फ line breaks पर split कीजिए। "
"Question five: दूसरा sentence लेने के लिए generator को list में convert कीजिए और index one लीजिए।",
# 12
"ये है किसी भी tokenization या sentence scenario की recipe। एक, split का output और असली tokenizer का output साथ साथ दिखाइए। दो, problems का नाम लीजिए: चिपका हुआ punctuation, contractions, possessives और abbreviations। "
"तीन, हर tricky string के लिए बताइए कौन सा rule उसे handle करता है: prefix, suffix, infix या exception। चार, अगर trace करने को कहा जाए, तो हर step order में दिखाइए: whitespace split, prefix, exception, suffix, done। "
"पाँच, sentences के लिए हर misleading dot list कीजिए, जैसे abbreviations, decimals, emails और URLs। और छह, spaCy के तीन facts याद रखिए: custom sentence rules parser से पहले आते हैं, doc dot sents एक generator है, और हर sentence एक Span है। "
"अगले lecture में हम Porter और Snowball के साथ stemming, lemmatization, और stop words को पूरी detail में पढ़ेंगे। मिलते हैं।",
]
